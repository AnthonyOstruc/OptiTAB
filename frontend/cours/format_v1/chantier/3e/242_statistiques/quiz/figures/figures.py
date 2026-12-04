# -*- coding: utf-8 -*-
r"""Figures du quiz « Statistiques » (3e, notion 242).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : données en bleu marine, éléments de réponse en vert
(corrigés), alertes en orange. Tableaux encadrés (en-têtes sur fond bleu clair), diagrammes en barres et histogramme
partant de 0, diagrammes circulaires, séries rangées en cases, nuages de points sur une droite graduée, feuilles de
tableur. Petit texte sans empattement réservé aux graduations et aux en-têtes (lettres et numéros du tableur).
Figures d'énoncé (sans vert, sans réponse) : a4 (pointures), b3 = b4 (livres lus), c2 (histogramme des plants),
c3 (feuille de calcul), c5 (diagramme du musée, axe à partir de 400).
Largeur ≤ 6,5 cm.
"""
import importlib.util
from math import cos, radians, sin
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig242_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, PETIT, ORANGE = _cours._f, _cours.PETIT, _cours.ORANGE

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteG/.style={text=otMuted,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  flM/.style={otMuted,line width=.8pt,-{Stealth[length=2mm]}},
  flV/.style={otGreenDark,line width=.9pt,-{Stealth[length=2.2mm]}},
  flO/.style={otOrange!85!black,line width=.9pt,-{Stealth[length=2.2mm]}},
}
"""

V = "otGreenDark"
FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py
GRAD = r"font=%s,text=otMuted,inner sep=1pt" % PETIT


def tz(*corps):
    out = []
    for c in corps:
        if isinstance(c, (list, tuple)):
            out += [x for x in c if x]
        elif c:
            out.append(c)
    return "\n".join([r"\begin{tikzpicture}[line cap=round]", *out, r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.5):
    s, yy = [], y
    for t, st in lignes:
        s.append(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(yy), t))
        yy -= (.8 if r"\dfrac" in t else dy)
    return s


def nb(v):
    return ("%g" % v).replace(".", "{,}")


def pile(etapes, ops=None, dy=1.2, x=0.0):
    """Calcul en colonne : boîtes reliées par des flèches, la dernière en vert ; opérations en orange à droite."""
    s = []
    for i, e in enumerate(etapes):
        c = V if i == len(etapes) - 1 else "otNavy"
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (%s,%s) {%s};" % (c, c, i, f(x), f(-dy * i), e))
    for i in range(len(etapes) - 1):
        s.append(r"\draw[flM] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if ops and ops[i]:
            s.append(r"\node[anchor=west,text=%s] at (%s,%s) {%s};" % (ORANGE, f(x + .25), f(-dy * i - dy / 2), ops[i]))
    return s


def grille(lignes, w0=1.9, w=.85, h=.62, hs=None, vertes=(), cols_vertes=(), lignes_vertes=()):
    """Tableau encadré : lignes = [(en-tête, [cases])] ; cases vertes (ligne, colonne), colonnes ou lignes vertes.
    Renvoie (code, largeur, hauteur)."""
    n, R = len(lignes[0][1]), len(lignes)
    hs = hs or [h] * R
    W = w0 + n * w
    ys = [0.0]
    for hh in hs:
        ys.append(ys[-1] - hh)
    H = -ys[-1]
    est_vert = lambda r, k: (r, k) in vertes or k in cols_vertes or r in lignes_vertes
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(w0), f(-H))]
    for r in range(R):
        for k in range(n):
            if est_vert(r, k):
                s.append(r"\fill[otGreen!22] (%s,%s) rectangle (%s,%s);" % (f(w0 + k * w), f(ys[r]), f(w0 + (k + 1) * w), f(ys[r + 1])))
    s.append(r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%s,%s);" % (f(W), f(-H)))
    for r in range(1, R):
        s.append(r"\draw[otNavy,line width=.6pt] (0,%s) -- (%s,%s);" % (f(ys[r]), f(W), f(ys[r])))
    for k in range(n):
        s.append(r"\draw[otNavy,line width=.6pt] (%s,0) -- (%s,%s);" % (f(w0 + k * w), f(w0 + k * w), f(-H)))
    for r, (ent, cases) in enumerate(lignes):
        ym = (ys[r] + ys[r + 1]) / 2
        s.append(r"\node[text=otNavy,align=center] at (%s,%s) {%s};" % (f(w0 / 2), f(ym), ent))
        for k, t in enumerate(cases):
            s.append(r"\node[text=%s] at (%s,%s) {%s};" % (V if est_vert(r, k) else "otInk", f(w0 + (k + .5) * w), f(ym), t))
    return s, W, H


def tableau(cx, larg, entetes, lignes, hauteurs, couleurs):
    """Tableau sans cadre : en-têtes gris, filet, lignes ; couleurs[k][j] par case."""
    s = [r"\node[anchor=base,text=otMuted,font=%s] at (%s,-.12) {%s};" % (PETIT, f(x), t) for x, t in zip(cx, entetes)]
    y = -.35
    s.append(r"\draw[otRule,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    for k, (ligne, hh) in enumerate(zip(lignes, hauteurs)):
        for j, (x, t) in enumerate(zip(cx, ligne)):
            s.append(r"\node[text=%s] at (%s,%s) {%s};" % (couleurs[k][j], f(x), f(y - hh / 2), t))
        y -= hh
        if k < len(lignes) - 1:
            s.append(r"\draw[otRule,line width=.4pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    return s, y


def feuille(cols, lignes, larg, vertes=(), oranges=(), grises=(), h=.55, wn=.5):
    """Feuille de tableur : lettres des colonnes et numéros des lignes sur fond bleu clair (petit texte) ;
    lignes[r][k] = contenu de la case (colonne k, ligne r + 1). Renvoie (code, largeur, hauteur)."""
    xs = [0.0, wn]
    for w in larg:
        xs.append(xs[-1] + w)
    R = len(lignes) + 1
    W, H = xs[-1], R * h
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(W), f(-h)), r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(wn), f(-H))]
    for r, ligne in enumerate(lignes):
        for k in range(len(cols)):
            fond = "otGreen!22" if (r, k) in vertes else ("otOrange!18" if (r, k) in oranges else None)
            if fond:
                s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (fond, f(xs[k + 1]), f(-(r + 1) * h), f(xs[k + 2]), f(-(r + 2) * h)))
    for r in range(R + 1):
        s.append(r"\draw[otMuted!70,line width=.5pt] (0,%s) -- (%s,%s);" % (f(-r * h), f(W), f(-r * h)))
    for x in xs:
        s.append(r"\draw[otMuted!70,line width=.5pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(-H)))
    for k, c in enumerate(cols):
        s.append(r"\node[font=%s,text=otNavy] at (%s,%s) {%s};" % (PETIT, f((xs[k + 1] + xs[k + 2]) / 2), f(-h / 2), c))
    for r, ligne in enumerate(lignes):
        y = -(r + 1.5) * h
        s.append(r"\node[font=%s,text=otNavy] at (%s,%s) {%d};" % (PETIT, f(wn / 2), f(y), r + 1))
        for k, t in enumerate(ligne):
            if t:
                c = V if (r, k) in vertes else (ORANGE if (r, k) in oranges else ("otMuted" if (r, k) in grises else "otInk"))
                s.append(r"\node[text=%s] at (%s,%s) {%s};" % (c, f((xs[k + 1] + xs[k + 2]) / 2), f(y), t))
    return s, W, H


def boite(nom, x, y, texte, coul="otNavy", fond=None, larg=None):
    opt = "draw=%s,line width=.8pt,rounded corners=3pt,inner sep=6pt,align=center,text=otInk" % coul
    if fond:
        opt += ",fill=%s" % fond
    if larg:
        opt += ",minimum width=%scm" % f(larg)
    return r"\node[%s] (%s) at (%s,%s) {%s};" % (opt, nom, f(x), f(y), texte)


def cases(vals, y=0.0, w=.75, g=.1, vertes=(), oranges=()):
    """Série écrite dans des cases (hauteur 0,6) ; indices verts ou orange."""
    s = []
    for i, v in enumerate(vals):
        x = i * (w + g)
        if i in vertes:
            fd, dr, tx = "otGreen!30", V, V
        elif i in oranges:
            fd, dr, tx = "otOrange!18", ORANGE, ORANGE
        else:
            fd, dr, tx = "otSky", "otNavy", "otInk"
        s += [r"\filldraw[fill=%s,draw=%s,line width=.7pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (fd, dr, f(x), f(y), f(x + w), f(y + .6)),
              r"\node[text=%s] at (%s,%s) {$%s$};" % (tx, f(x + w / 2), f(y + .3), nb(v))]
    return s, len(vals) * (w + g) - g


def axe_y(y0, y1, pas, unite, W, base=0, titre=None):
    """Graduations verticales (petit texte) et quadrillage clair, de y0 à y1 ; base = valeur placée en y = 0."""
    s, k = [], y0
    while k <= y1 + 1e-9:
        y = (k - base) * unite
        if k > y0:
            s.append(r"\draw[otRule,line width=.35pt] (0,%s) -- (%s,%s);" % (f(y), f(W), f(y)))
        s += [r"\draw[otMuted,line width=.6pt] (-.08,%s) -- (0,%s);" % (f(y), f(y)),
              r"\node[%s,anchor=east] at (-.12,%s) {%s};" % (GRAD, f(y), nb(k))]
        k += pas
    H = (y1 - base) * unite + .35
    s.append(r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (0,0) -- (0,%s);" % f(H))
    if titre:
        s.append(r"\node[text=otMuted,anchor=south west] at (.1,%s) {%s};" % (f(H - .05), titre))
    return s


# ====================================================================== quiz 1 : effectifs et fréquences
FIGURES["a1_corrige"] = tz(
    boite("P", 0, 0, r"\textcolor{otNavy}{population}\\les $25$ élèves de la classe", larg=4.6),
    boite("C", 0, -2.15, r"\textcolor{otGreenDark}{caractère}\\le nombre de frères et sœurs\\($0$, $1$, $2$\dots{} pour chaque élève)",
          coul=V, fond="otGreen!10", larg=4.6),
    r"\draw[flM] (P.south) -- (C.north) node[midway,right=3pt,text=otMuted] {on demande à chacun};",
    notes(-2.3, -3.05, [(r"effectif total : $N = 25$ réponses", "noteG")]))

_s = []
for _k in range(25):
    _r, _c = divmod(_k, 5)
    _st = "fill=otGreen!45,draw=otGreenDark" if _k < 7 else "fill=otSky,draw=otNavy"
    _s.append(r"\filldraw[%s,line width=.5pt] (%s,%s) rectangle (%s,%s);" % (_st, f(_c * .46), f(-_r * .46), f(_c * .46 + .4), f(-_r * .46 + .4)))
FIGURES["a2_corrige"] = tz(_s, notes(2.6, .45, [(r"$7$ votants sur $25$", "noteV"), (r"$\dfrac{7}{25} = 0{,}28$", "noteN"),
                                               (r"$0{,}28 = \dfrac{28}{100} = 28\,\%$", "noteV")]))
FIGURES["a3_corrige"] = tz(pile([r"$48\,\%$ de $75$", r"$0{,}48 \times 75$", r"$36$ personnes"], [r"$48\,\% = 0{,}48$", ""]),
                           notes(-1.5, -2.85, [(r"contrôle : $36 \div 75 = 0{,}48$", "noteV")]))

POINTURES = [36, 37, 38, 39]
EFF_P = [3, 6, 7, 4]
_s, _W, _H = grille([("pointure", ["$%d$" % v for v in POINTURES]), ("effectif", ["$%d$" % v for v in EFF_P])], w0=1.9, w=.9)
FIGURES["a4_enonce"] = tz(_s)
_s, _W, _H = grille([("pointure", ["$%d$" % v for v in POINTURES]), ("effectif", ["$%d$" % v for v in EFF_P]),
                     (r"effectif\\cumulé", ["$3$", "$9$", "$16$", "$20$"]), ("fréquence", [r"$0{,}15$", r"$0{,}3$", r"$0{,}35$", r"$0{,}2$"])],
                    w0=2.0, w=.95, hs=[.62, .62, .9, .62], vertes={(1, 2), (2, 2), (3, 1), (3, 3)})
FIGURES["a4_corrige"] = tz(_s, notes(0, -_H - .2, [(r"cumul de $38$ : $3 + 6 + 7 = 16$", "noteV"),
                                                  (r"fréquence de $39$ : $\dfrac{4}{20} = 0{,}2 = 20\,\%$", "noteV")]))
DONNEES["pointures"] = (POINTURES, EFF_P)

_s, _y = tableau((1.4, 3.75, 5.45), 6.3, ["viennoiserie", "effectif", "fréquence"],
                 [["croissants", "$66$", r"$0{,}44$"], ["pains au chocolat", "$57$", r"$0{,}38$"],
                  ["autres", "$27$", r"$0{,}18$"], ["total", "$150$", "$1$"]],
                 [.62] * 4, [["otNavy", "otInk", V], ["otNavy", "otInk", "otInk"], ["otNavy", V, "otInk"], ["otMuted", "otInk", V]])
FIGURES["a5_corrige"] = tz(_s, notes(0, _y - .2, [(r"$150 - 66 - 57 = 27$", "noteV"), (r"$0{,}44 < 0{,}5$ : moins de la moitié", "noteO"),
                                                (r"$\dfrac{57}{150} = 38\,\%$, et non $57\,\%$", "noteO")]))
DONNEES["viennoiseries"] = (150, 66, 57, 27)


# ====================================================================== quiz 2 : moyenne, médiane, étendue
def barres_moy(vals, m, U, w, g, vertes=(), oranges=(), lab_moy="moyenne", moy_gauche=False):
    s, n = [], len(vals)
    L = n * (w + g) - g
    s.append(r"\draw[otMuted,line width=.6pt] (-.25,0) -- (%s,0);" % f(L + .25))
    for i, v in enumerate(vals):
        x = i * (w + g)
        st = "fill=otGreen!40,draw=otGreenDark" if i in vertes else ("fill=otOrange!30,draw=%s" % ORANGE if i in oranges else "fill=otSky,draw=otNavy")
        c = V if i in vertes else (ORANGE if i in oranges else "otInk")
        s += [r"\filldraw[%s,line width=.6pt] (%s,0) rectangle (%s,%s);" % (st, f(x), f(x + w), f(v * U)),
              r"\node[anchor=north,text=%s] at (%s,-.05) {$%s$};" % (c, f(x + w / 2), nb(v))]
    hm = m * U
    s.append(r"\draw[otGreenDark,line width=1.1pt,dash pattern=on 5pt off 3pt] (-.25,%s) -- (%s,%s);" % (f(hm), f(L + .25), f(hm)))
    if moy_gauche:
        s.append(r"\node[anchor=south west,text=otGreenDark] at (-.25,%s) {%s $%s$};" % (f(hm + .04), lab_moy, nb(m)))
    else:
        s.append(r"\node[anchor=west,text=otGreenDark] at (%s,%s) {%s $%s$};" % (f(L + .3), f(hm), lab_moy, nb(m)))
    return s, L


_s, _L = barres_moy([12, 5, 17, 8], 10.5, .15, .7, .35)
FIGURES["b1_corrige"] = tz(_s, notes(-.25, -.6, [(r"somme : $12 + 5 + 17 + 8 = 42$", "noteN"), (r"moyenne : $42 \div 4 = 10{,}5$", "noteV")]))

_s1, _L = cases([9, 2, 14, 5, 7], y=0, oranges=(2,))
_s2, _L = cases([2, 5, 7, 9, 14], y=-1.45, vertes=(2,))
FIGURES["b2_corrige"] = tz(
    r"\node[text=otMuted,anchor=south west] at (0,.68) {dans l'ordre donné};", _s1, _s2,
    r"\draw[flM] (%s,.3) -- (%s,-1.15);" % (f(_L + .3), f(_L + .3)),
    r"\node[text=otMuted,anchor=west] at (%s,-.42) {on range};" % f(_L + .42),
    [r"\node[%s,anchor=north] at (%s,-1.5) {%d};" % (GRAD, f(i * .85 + .375), i + 1) for i in range(5)],
    r"\node[%s,anchor=east] at (-.1,-1.66) {rang};" % GRAD,
    notes(0, -2.0, [(r"$5$ valeurs : rang $\dfrac{5 + 1}{2} = 3$", "noteN"), (r"médiane : $7$, et non $14$", "noteV")]))

LIVRES = [0, 1, 2, 3, 5]
ELEVES = [4, 6, 8, 5, 2]
_s, _W, _H = grille([("livres lus", ["$%d$" % v for v in LIVRES]), ("élèves", ["$%d$" % v for v in ELEVES])], w0=1.9, w=.85)
FIGURES["b3_enonce"] = tz(_s)
FIGURES["b4_enonce"] = FIGURES["b3_enonce"]
DONNEES["livres"] = (LIVRES, ELEVES)
_s, _W, _H = grille([("livres", ["$%d$" % v for v in LIVRES] + ["total"]), ("élèves", ["$%d$" % v for v in ELEVES] + ["$25$"]),
                     ("produit", ["$%d$" % (a * b) for a, b in zip(LIVRES, ELEVES)] + ["$47$"])],
                    w0=1.55, w=.8, lignes_vertes=(2,))
FIGURES["b3_corrige"] = tz(_s, notes(0, -_H - .2, [(r"moyenne : $47 \div 25 = 1{,}88$ livre par élève", "noteV"),
                                                  (r"on divise par $25$ élèves, pas par $5$", "noteO")]))
_s, _W, _H = grille([("livres lus", ["$%d$" % v for v in LIVRES]), ("élèves", ["$%d$" % v for v in ELEVES]),
                     (r"effectif\\cumulé", ["$4$", "$10$", "$18$", "$23$", "$25$"])], w0=1.9, w=.85, hs=[.62, .62, .9], cols_vertes=(2,))
FIGURES["b4_corrige"] = tz(_s, notes(0, -_H - .2, [(r"$N = 25$ : rang $\dfrac{25 + 1}{2} = 13$", "noteN"),
                                                  (r"$10 < 13 \leqslant 18$ : le $13^{\text{e}}$ élève a lu $2$ livres", "noteV"),
                                                  (r"médiane : $2$ livres", "noteV")]))

TEMPS = [38, 41, 42, 44, 45, 47, 79]
_s, _L = barres_moy(TEMPS, 48, .05, .5, .2, vertes=(3,), oranges=(6,), moy_gauche=True)
FIGURES["b5_corrige"] = tz(_s, r"\node[anchor=south,text=%s] at (%s,%s) {valeur extrême};" % (ORANGE, f(6 * .7 + .25), f(79 * .05 + .05)),
                           notes(-.25, -.6, [(r"médiane : $4^{\text{e}}$ valeur sur $7$, $44$ min", "noteV"),
                                             (r"moyenne : $336 \div 7 = 48$ min", "noteV"), (r"un seul temps au-dessus de la moyenne", "noteV"),
                                             (r"étendue : $79 - 38 = 41$ min", "noteV")]))
DONNEES["temps"] = TEMPS


# ====================================================================== quiz 3 : représenter, tableur, comparer
_R = 1.3
FIGURES["c1_corrige"] = tz(
    r"\fill[otSky] (0,0) -- (27:%s) arc[start angle=27,end angle=-270,radius=%s] -- cycle;" % (f(_R), f(_R)),
    r"\fill[otGreen!45] (0,0) -- (90:%s) arc[start angle=90,end angle=27,radius=%s] -- cycle;" % (f(_R), f(_R)),
    r"\draw[otNavy,line width=.8pt] (0,0) circle (%s);" % f(_R),
    r"\draw[otGreenDark,line width=.9pt] (90:%s) -- (0,0) -- (27:%s);" % (f(_R), f(_R)),
    r"\draw[otGreenDark,line width=.8pt] (90:.42) arc[start angle=90,end angle=27,radius=.42];",
    r"\node[text=otGreenDark,anchor=south west] at (58.5:%s) {natation : $63^\circ$};" % f(_R + .1),
    notes(-1.6, -1.55, [(r"fréquence : $\dfrac{21}{120} = 0{,}175$", "noteN"), (r"angle : $360^\circ \times 0{,}175 = 63^\circ$", "noteV"),
                        (r"le reste : $360^\circ - 63^\circ = 297^\circ$", "noteG")]))

CLASSES = [10, 20, 30, 40, 50]
PLANTS = [6, 14, 12, 8]


def histo(vertes=False):
    U, cw, x0 = .2, 1.25, .25
    W = x0 + 4 * cw + .3
    s = axe_y(0, 14, 2, U, W, titre="effectif")
    for i, e in enumerate(PLANTS):
        a = x0 + i * cw
        v = vertes and i >= 2
        st = "fill=otGreen!40,draw=otGreenDark" if v else "fill=otSky,draw=otNavy"
        s.append(r"\filldraw[%s,line width=.6pt] (%s,0) rectangle (%s,%s);" % (st, f(a), f(a + cw), f(e * U)))
        if v:
            s.append(r"\node[anchor=north,text=otGreenDark] at (%s,%s) {$%d$};" % (f(a + cw / 2), f(e * U - .06), e))
    for i, b in enumerate(CLASSES):
        x = x0 + i * cw
        s += [r"\draw[otMuted,line width=.6pt] (%s,0) -- (%s,-.08);" % (f(x), f(x)), r"\node[%s,anchor=north] at (%s,-.12) {%d};" % (GRAD, f(x), b)]
    s += [r"\draw[otMuted,line width=.7pt] (0,0) -- (%s,0);" % f(W), r"\node[text=otMuted,anchor=north] at (%s,-.48) {hauteur (cm)};" % f(W / 2)]
    return s


FIGURES["c2_enonce"] = tz(histo())
FIGURES["c2_corrige"] = tz(histo(True), notes(0, -1.05, [(r"au moins $30$ cm : classes $[30\ ;\ 40[$ et $[40\ ;\ 50[$", "noteV"),
                                                         (r"$12 + 8 = 20$ plants sur $40$", "noteV")]))
DONNEES["plants"] = (CLASSES, PLANTS)

TAB_C3 = [(2, 6), (5, 3), (9, 1)]
_s, _W, _H = feuille(["A", "B"], [["valeur", "effectif"]] + [["$%d$" % a, "$%d$" % b] for a, b in TAB_C3], [1.6, 1.6])
FIGURES["c3_enonce"] = tz(_s)
_s, _W, _H = feuille(["A", "B", "C"], [["valeur", "effectif", "produit"]] + [["$%d$" % a, "$%d$" % b, "$%d$" % (a * b)] for a, b in TAB_C3]
                     + [["total", "$10$", "$36$"]], [1.5, 1.5, 1.5],
                     vertes={(1, 2), (2, 2), (3, 2), (4, 1), (4, 2)}, grises={(4, 0)})
FIGURES["c3_corrige"] = tz(_s, notes(0, -_H - .2, [(r"\texttt{SOMMEPROD} : $12 + 15 + 9 = 36$", "noteV"),
                                                  (r"\texttt{SOMME} : $6 + 3 + 1 = 10$", "noteV"), (r"résultat : $36 \div 10 = 3{,}6$", "noteV")]))
DONNEES["tableur"] = TAB_C3

NORA = [7, 8, 8, 9, 8]
SACHA = [4, 10, 9, 10, 7]


def nuages():
    u, x0, a, b = .45, 1.2, 3, 11
    X = lambda v: x0 + (v - a) * u
    s = []
    for nom, vals, y, c in (("Nora", NORA, 0, "otNavy"), ("Sacha", SACHA, -1.35, ORANGE)):
        s += [r"\draw[otMuted,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(X(a)), f(y), f(X(b)), f(y)),
              r"\node[anchor=east,text=%s] at (%s,%s) {%s};" % (c, f(X(a) - .15), f(y + .2), nom)]
        vus = {}
        for v in vals:
            k = vus.get(v, 0)
            vus[v] = k + 1
            s.append(r"\fill[%s] (%s,%s) circle (2.5pt);" % (c, f(X(v)), f(y + .16 + .21 * k)))
        lo, hi = min(vals), max(vals)
        s += [r"\draw[otGreenDark,line width=.9pt,{Bar[width=5pt]}-{Bar[width=5pt]}] (%s,%s) -- (%s,%s);" % (f(X(lo)), f(y - .2), f(X(hi)), f(y - .2)),
              r"\node[anchor=west,text=otGreenDark] at (%s,%s) {étendue $%d$};" % (f(X(b) + .2), f(y), hi - lo)]
    for v in range(a, b + 1):
        s += [r"\draw[otMuted,line width=.5pt] (%s,-1.35) -- (%s,-1.41);" % (f(X(v)), f(X(v))),
              r"\node[%s,anchor=north] at (%s,-1.86) {%d};" % (GRAD, f(X(v)), v)]
    return s


FIGURES["c4_corrige"] = tz(nuages(), notes(0, -2.3, [(r"moyennes : $40 \div 5 = 8$ points pour les deux", "noteN"),
                                                       (r"étendue $2$ contre $6$ : Nora est plus régulière", "noteV")]))
DONNEES["tirs"] = (NORA, SACHA)

MUSEE = [("samedi", 412), ("dimanche", 436)]


def musee(U=.075, W=3.4, cx=(.95, 2.35), bw=.62, noms=None, depart=400, haut=440, pas=10, titre=None):
    s = axe_y(depart, haut, pas, U, W, base=depart, titre=titre)
    for (j, v), x, nm in zip(MUSEE, cx, noms or [m[0] for m in MUSEE]):
        s += [r"\filldraw[fill=otSky,draw=otNavy,line width=.6pt] (%s,0) rectangle (%s,%s);" % (f(x - bw / 2), f(x + bw / 2), f((v - depart) * U)),
              r"\node[anchor=north,text=otInk] at (%s,-.08) {%s};" % (f(x), nm)]
    s.append(r"\draw[otMuted,line width=.7pt] (0,0) -- (%s,0);" % f(W))
    return s


FIGURES["c5_enonce"] = tz(musee(titre="visiteurs"))
_g = musee(U=.06, W=2.2, cx=(.55, 1.75), bw=.45, noms=["sam.", "dim."])
_d = musee(U=2.4 / 440, W=2.2, cx=(.6, 1.6), bw=.5, noms=["sam.", "dim."], depart=0, haut=400, pas=100)
_fl = r"otGreenDark,line width=.8pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}"
FIGURES["c5_corrige"] = tz(
    _g,
    [r"\draw[%s] (%s,0) -- (%s,%s);" % (_fl, f(x), f(x), f(h * .06)) for x, h in ((.87, 12), (2.07, 36))],
    r"\node[anchor=west,text=otGreenDark] at (.92,%s) {$12$};" % f(6 * .06),
    r"\node[anchor=west,text=otGreenDark] at (2.12,%s) {$36$};" % f(18 * .06),
    r"\node[text=%s,anchor=south] at (1.1,2.9) {axe à partir de $400$};" % ORANGE,
    r"\begin{scope}[xshift=3.6cm]", _d,
    r"\node[text=otNavy,anchor=south] at (1.1,2.9) {axe à partir de $0$};", r"\end{scope}",
    notes(-.6, -.6, [(r"vu sur le dessin : $36 \div 12 = 3$ fois plus haut", "noteO"),
                     (r"en réalité : $436 - 412 = 24$ visiteurs de plus", "noteV"),
                     (r"$24 \div 412 \approx 0{,}058$ : environ $6\,\%$ de hausse", "noteV")]))
DONNEES["musee"] = MUSEE


# ====================================================================== épreuve : le saut en longueur
SAUTS = [3.5, 3.8, 4.0, 4.3, 4.6]
EFF_S = [2, 5, 7, 4, 2]
LG = ["$%s$" % nb(v) if v != 4 else "$4{,}0$" for v in SAUTS]
_s, _W, _H = grille([("longueur", LG), ("effectif", ["$%d$" % e for e in EFF_S]),
                     ("fréquence", [r"$0{,}1$", r"$0{,}25$", r"$0{,}35$", r"$0{,}2$", r"$0{,}1$"])], w0=1.8, w=.85, cols_vertes=(1,))
FIGURES["x1_corrige"] = tz(_s, notes(0, -_H - .2, [(r"$N = 2 + 5 + 7 + 4 + 2 = 20$", "noteN"),
                                                  (r"fréquence de $3{,}8$ m : $\dfrac{5}{20} = 0{,}25 = 25\,\%$", "noteV")]))
DONNEES["sauts"] = (SAUTS, EFF_S)


def secteurs():
    r = 1.35
    parts = [(r"$3{,}5$ m", 36), (r"$3{,}8$ m", 90), (r"$4{,}0$ m", 126), (r"$4{,}3$ m", 72), (r"$4{,}6$ m", 36)]
    fonds = ["otSky", "otGreen!45", "otNavy!22", "otSky", "otNavy!22"]
    s, a = [], 90
    for (lab, ang), fd in zip(parts, fonds):
        s.append(r"\fill[%s] (0,0) -- (%s:%s) arc[start angle=%s,end angle=%s,radius=%s] -- cycle;" % (fd, a, f(r), a, a - ang, f(r)))
        a -= ang
    a = 90
    for lab, ang in parts:
        s.append(r"\draw[white,line width=1.2pt] (0,0) -- (%s:%s);" % (a, f(r)))
        a -= ang
    s += [r"\draw[otNavy,line width=.8pt] (0,0) circle (%s);" % f(r),
          r"\draw[otGreenDark,line width=.9pt] (54:%s) -- (0,0) -- (-36:%s);" % (f(r), f(r)),
          r"\draw[otGreenDark,line width=.8pt] (54:.32) -- (%s,%s) -- (-36:.32);" % (f(.32 * (cos(radians(54)) + cos(radians(-36)))), f(.32 * (sin(radians(54)) + sin(radians(-36)))))]
    a = 90
    for (lab, ang), fd in zip(parts, fonds):
        m = a - ang / 2
        c = V if fd.startswith("otGreen") else "otInk"
        s.append(r"\node[align=center,anchor=%s,text=%s] at (%s:%s) {%s\\$%d^\circ$};" % (_cours._ancre(m), c, f(m), f(r + .12), lab, ang))
        a -= ang
    return s


FIGURES["x2_corrige"] = tz(secteurs(), notes(-2.2, -2.35, [(r"$3{,}8$ m : $360^\circ \times 0{,}25 = 90^\circ$", "noteV"),
                                                          (r"contrôle : $36 + 90 + 126 + 72 + 36 = 360$", "noteG")]))
_s, _W, _H = grille([("longueur", LG + ["total"]), ("effectif", ["$%d$" % e for e in EFF_S] + ["$20$"]),
                     ("produit", ["$7$", "$19$", "$28$", r"$17{,}2$", r"$9{,}2$", r"$80{,}4$"])], w0=1.6, w=.8, lignes_vertes=(2,))
FIGURES["x3_corrige"] = tz(_s, notes(0, -_H - .2, [(r"moyenne : $80{,}4 \div 20 = 4{,}02$ m", "noteV"),
                                                  (r"on divise par $20$ sauteurs, pas par $5$", "noteO")]))
_s, _W, _H = grille([("longueur", LG), ("effectif", ["$%d$" % e for e in EFF_S]), (r"effectif\\cumulé", ["$2$", "$7$", "$14$", "$18$", "$20$"])],
                    w0=1.8, w=.85, hs=[.62, .62, .9], cols_vertes=(2,))
FIGURES["x4_corrige"] = tz(_s, notes(0, -_H - .2, [(r"$N = 20$, pair : rangs $10$ et $11$", "noteN"),
                                                  (r"$7 < 10$ et $11 \leqslant 14$ : rangs $8$ à $14$, $4{,}0$ m", "noteV"),
                                                  (r"médiane : $\dfrac{4{,}0 + 4{,}0}{2} = 4{,}0$ m", "noteV")]))


def droite_sauts():
    u, a, b = 4.3, 3.4, 4.7
    X = lambda v: (v - a) * u
    s = [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (-.1,0) -- (%s,0);" % f(X(b) + .25)]
    for k in range(14):
        v = a + k / 10
        s.append(r"\draw[otMuted,line width=.5pt] (%s,-.06) -- (%s,.06);" % (f(X(v)), f(X(v))))
    for v, e in zip(SAUTS, EFF_S):
        s.append(r"\node[%s,anchor=north] at (%s,-.1) {%s};" % (GRAD, f(X(v)), nb(v) if v != 4 else "4,0"))
        c = V if v in (3.5, 4.6) else "otNavy"
        s += [r"\fill[%s] (%s,%s) circle (2.4pt);" % (c, f(X(v)), f(.18 + .22 * k)) for k in range(e)]
    y = .18 + .22 * 6 + .35
    s += [r"\draw[decorate,decoration={brace,amplitude=5pt},otGreenDark,line width=.8pt] (%s,%s) -- (%s,%s);" % (f(X(3.5)), f(y), f(X(4.6)), f(y)),
          r"\node[anchor=south,text=otGreenDark] at (%s,%s) {étendue : $4{,}6 - 3{,}5 = 1{,}1$ m};" % (f(X(4.05)), f(y + .2))]
    return s


FIGURES["x5_corrige"] = tz(droite_sauts(), notes(-.1, -.55, [(r"un point par sauteur : on lit les deux extrêmes", "noteG"),
                                                             (r"$7 - 2 = 5$ (des effectifs) n'est pas l'étendue", "noteO")]))
FIGURES["x6_corrige"] = tz(
    boite("A", 0, 0, r"\textcolor{otNavy}{club 1}\\$20$ sauteurs\\somme $80{,}4$ m"),
    boite("B", 3.45, 0, r"\textcolor{otNavy}{club 2}\\$10$ sauteurs\\$10 \times 4{,}38 = 43{,}8$ m"),
    boite("G", 1.7, -2.35, r"\textcolor{otGreenDark}{les deux clubs}\\$30$ sauteurs, $80{,}4 + 43{,}8 = 124{,}2$ m\\[7pt]$\dfrac{124{,}2}{30} = 4{,}14$ m",
          coul=V, fond="otGreen!10"),
    r"\draw[flM] (A.south) -- (G.north -| A.south);", r"\draw[flM] (B.south) -- (G.north -| B.south);",
    notes(-1.3, -3.6, [(r"et non $\dfrac{4{,}02 + 4{,}38}{2} = 4{,}2$ : effectifs différents", "noteO"),
                       (r"écarts : $0{,}12$ avec $4{,}02$ et $0{,}24$ avec $4{,}38$", "noteV")]))
_s, _W, _H = feuille(["A", "B"], [["longueur", "effectif"]] + [[LG[i], "$%d$" % EFF_S[i]] for i in range(5)], [1.5, 1.5],
                     oranges={(i, 0) for i in range(1, 6)})
FIGURES["x7_corrige"] = tz(_s, notes(0, -_H - .2, [(r"\texttt{=MOYENNE(A2:A6)} : colonne A seule", "noteO"),
                                                  (r"$20{,}2 \div 5 = 4{,}04$ : effectifs oubliés", "noteO"),
                                                  (r"\texttt{=SOMMEPROD(A2:A6;B2:B6)}", "noteV"),
                                                  (r"\texttt{/SOMME(B2:B6)} : $80{,}4 \div 20 = 4{,}02$", "noteV")]))
_s, _y = tableau((1.15, 3.35, 5.15), 6.2, ["indicateur", "club 1", "club 2"],
                 [["moyenne", r"$4{,}02$ m", r"$4{,}38$ m"], ["médiane", r"$4{,}0$ m", r"$4{,}4$ m"], ["étendue", r"$1{,}1$ m", r"$0{,}5$ m"]],
                 [.62] * 3, [["otNavy", "otInk", "otInk"], ["otNavy", V, V], ["otNavy", "otInk", V]])
FIGURES["x8_corrige"] = tz(_s, notes(0, _y - .2, [(r"étendue plus petite : club 2 moins dispersé", "noteV"),
                                                (r"médiane : au moins la moitié des valeurs de", "noteV"),
                                                (r"chaque côté ($\leqslant 4{,}0$ m ; $\geqslant 4{,}4$ m)", "noteV"),
                                                (r"meilleur saut du club 2 : au moins $4{,}4$ m,", "noteO"),
                                                (r"pas forcément plus de $4{,}6$ m", "noteO")]))
