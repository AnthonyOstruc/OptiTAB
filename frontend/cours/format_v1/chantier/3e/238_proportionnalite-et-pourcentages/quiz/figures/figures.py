# -*- coding: utf-8 -*-
r"""Figures du quiz « Proportionnalité et pourcentages » (3e, notion 238).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : tableaux de proportionnalité avec la flèche du
coefficient à droite, chaînes de coefficients multiplicateurs (boîtes reliées par des flèches courbes), barres
partagées en parts égales (ratios, pourcentages), barres comparées (évolutions), résolutions en colonne ;
vert foncé = éléments de réponse (corrigés seulement).
Une figure d'énoncé (a2) : le graphique du tarif de location à lire, sans vert et sans marque.
Largeur ≤ 6,5 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig238_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, PETIT, ORANGE, axe, chaine, _barre, LAB = _cours._f, _cours.PETIT, _cours.ORANGE, _cours.axe, _cours.chaine, _cours._barre, _cours.LAB

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteG/.style={text=otMuted,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  flM/.style={otMuted,line width=.8pt,-{Stealth[length=2mm]}},
}
"""

V = "otGreenDark"
FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def tz(*corps):
    out = []
    for c in corps:
        if isinstance(c, (list, tuple)):
            out += [x for x in c if x]
        elif c:
            out.append(c)
    return "\n".join([r"\begin{tikzpicture}[line cap=round]", *out, r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.5):
    return [r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes)]


def vert(t):
    return r"\textcolor{otGreenDark}{%s}" % t


def tab(entetes, l1, l2, coef, vertc=True, w0=2.3, w=1.2, h=.72):
    """Tableau de proportionnalité (style du cours) : flèche du coefficient à droite, de la ligne 1 à la ligne 2."""
    s = []
    for r, (ent, ligne) in enumerate(((entetes[0], l1), (entetes[1], l2))):
        y = -r * h
        s.append(r"\fill[otSky] (0,%s) rectangle (%s,%s);" % (f(y), f(w0), f(y - h)))
        s.append(r"\node[txt,text=otNavy] at (%s,%s) {%s};" % (f(w0 / 2), f(y - h / 2), ent))
        for k, v in enumerate(ligne):
            s.append(r"\node[text=otInk] at (%s,%s) {$%s$};" % (f(w0 + (k + .5) * w), f(y - h / 2), v))
    n = len(l1)
    W = w0 + n * w
    s += [r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%s,%s);" % (f(W), f(-2 * h)),
          r"\draw[otNavy,line width=.7pt] (0,%s) -- (%s,%s);" % (f(-h), f(W), f(-h))]
    for k in range(n):
        s.append(r"\draw[otNavy,line width=.7pt] (%s,0) -- (%s,%s);" % (f(w0 + k * w), f(w0 + k * w), f(-2 * h)))
    st, c = ("flV", V) if vertc else ("fl", "otNavy")
    s += [r"\draw[%s] (%s,%s) to[out=0,in=0,looseness=1.6] (%s,%s);" % (st, f(W + .1), f(-h / 2), f(W + .1), f(-1.5 * h)),
          r"\node[text=%s,anchor=west] at (%s,%s) {$\times %s$};" % (c, f(W + .62), f(-h), coef)]
    return s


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


def tableau(cx, larg, entetes, lignes, hauteurs, couleurs):
    """Tableau sans cadre : en-têtes gris, filet, lignes sur la ligne de base ; couleurs[k][j] par case."""
    s = [r"\node[anchor=base,text=otMuted,font=%s] at (%s,-.12) {%s};" % (PETIT, f(x), t) for x, t in zip(cx, entetes)]
    y = -.35
    s.append(r"\draw[otRule,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    for k, (ligne, hh) in enumerate(zip(lignes, hauteurs)):
        for j, (x, t) in enumerate(zip(cx, ligne)):
            s.append(r"\node[anchor=base,text=%s] at (%s,%s) {%s};" % (couleurs[k][j], f(x), f(y - hh / 2 - .1), t))
        y -= hh
        if k < len(lignes) - 1:
            s.append(r"\draw[otRule,line width=.4pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    return s, y


def evolution(v1, v2, lab1, lab2, t1, t2, u, ecart, x0=1.25):
    """Deux barres comparées (départ, arrivée) ; la partie gagnée (orange) ou perdue (pointillés orange) est accolée."""
    H, y2 = .45, -.8
    lo = min(v1, v2)
    s = [r"\node[anchor=east,text=otMuted] at (%s,%s) {%s};" % (f(x0 - .12), f(H / 2), lab1),
         r"\node[anchor=east,text=otMuted] at (%s,%s) {%s};" % (f(x0 - .12), f(y2 + H / 2), lab2),
         r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (%s,0) rectangle (%s,%s);" % (f(x0), f(x0 + v1 * u), f(H)),
         r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y2), f(x0 + lo * u), f(y2 + H))]
    if v2 > v1:
        s.append(r"\filldraw[fill=otOrange!30,draw=%s,line width=.7pt] (%s,%s) rectangle (%s,%s);" % (ORANGE, f(x0 + v1 * u), f(y2), f(x0 + v2 * u), f(y2 + H)))
    else:
        s.append(r"\draw[%s,line width=.7pt,dash pattern=on 2.5pt off 1.5pt] (%s,%s) rectangle (%s,%s);" % (ORANGE, f(x0 + v2 * u), f(y2), f(x0 + v1 * u), f(y2 + H)))
    s += [r"\draw[otMuted,line width=.5pt,dash pattern=on 2pt off 1.6pt] (%s,%s) -- (%s,%s);" % (f(x0 + v1 * u), f(H), f(x0 + v1 * u), f(y2 + H)),
          r"\node[anchor=west,text=otInk] at (%s,%s) {%s};" % (f(x0 + v1 * u + .1), f(H / 2), t1),
          r"\node[anchor=west,text=otInk] at (%s,%s) {%s};" % (f(x0 + max(v1, v2) * u + .1), f(y2 + H / 2), t2),
          r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},%s,line width=.7pt] (%s,%s) -- (%s,%s);"
          % (ORANGE, f(x0 + lo * u), f(y2 - .1), f(x0 + max(v1, v2) * u), f(y2 - .1)),
          r"\node[anchor=north,text=%s] at (%s,%s) {%s};" % (ORANGE, f(x0 + (v1 + v2) / 2 * u), f(y2 - .32), ecart)]
    return s


# ====================================================================== épreuve : la coopérative de jus de pomme
FIGURES["x1_corrige"] = tz(
    tab(("masse (kg)", "jus (L)"), ("50", "100"), ("32", "64"), "0{,}64"),
    notes(0, -1.75, [(r"$32 \div 50 = 0{,}64$ : $1$ kg donne $0{,}64$ L", "noteV")]))
DONNEES["x1"] = {"masses": (50, 100), "volumes": (32, 64), "coef": 0.64}

FIGURES["x2_corrige"] = tz(
    tab(("masse (kg)", "jus (L)"), ("50", "125"), ("32", vert("80")), "0{,}64"),
    notes(0, -1.75, [(r"$125 \times 0{,}64 = 80$ L", "noteV"), (r"ou : $125 = 2{,}5 \times 50$, donc $2{,}5 \times 32 = 80$", "noteG")]))
DONNEES["x2"] = {"masses": (50, 125), "volumes": (32, 80)}

FIGURES["x3_corrige"] = tz(
    tab(("masse (kg)", "jus (L)"), ("50", vert("325")), ("32", "208"), "0{,}64", vertc=False),
    notes(0, -1.75, [(r"on remonte : $208 \div 0{,}64 = 325$ kg", "noteV"), (r"produit en croix : $\dfrac{208 \times 50}{32} = 325$", "noteG")], dy=.6))
DONNEES["x3"] = {"masses": (50, 325), "volumes": (32, 208)}

FIGURES["x4_corrige"] = tz(_barre(6, [(5, "otOrange!25"), (1, "otNavy!30")], W=6.0, haut=r"$54$ L : $6$ parts de $9$ L",
                                  bas=[(0, 5, r"pomme : $5 \times 9 = 45$ L", V), (5, 6, r"cassis\\$9$ L", "otMuted")]))
DONNEES["x4"] = {"total": 54, "parts": (5, 1), "part": 9}

FIGURES["x5_corrige"] = tz(pile([r"sur le plan : $6{,}5$ cm", r"en réalité : $13\,000$ cm", r"$130$ m"],
                                [r"$\times 2\,000$ (échelle)", r"$\div 100$ : des cm aux m"], dy=1.3))
DONNEES["x5"] = {"plan": 6.5, "echelle": 2000, "reel_cm": 13000, "reel_m": 130}


def f_x6():
    O = ORANGE
    s, _ = tableau((.75, 2.85, 5.0), 5.9, ["évolution", "calcul", "résultat"],
                   [[r"$-35\ \%$", r"$2{,}80 \times 0{,}65$", r"$1{,}82$ €"],
                    [r"$+10\ \%$", r"$2{,}80 \times 1{,}1$", r"$3{,}08$ €"],
                    [r"$+5\ \%$", r"$2{,}80 \times 1{,}05$", r"$2{,}94$ €"],
                    [r"part", r"$9 \div 60$", r"$15\ \%$"]],
                   [.6] * 4, [["otInk", O, V]] * 4)
    s += notes(0, -3.0, [(r"$3{,}08 \neq 2{,}90$ et $15\ \% \neq 9\ \%$", "noteO"), (r"retour : $2{,}94 \div 1{,}05 = 2{,}80$ €", "noteV")])
    return tz(s)


FIGURES["x6_corrige"] = f_x6()
DONNEES["x6"] = {"prix": 2.8, "lignes": [(0.65, 1.82), (1.1, 3.08), (1.05, 2.94)], "part": (9, 60, 15)}

FIGURES["x7_corrige"] = tz(
    evolution(2400, 2616, "2025", "2026", r"$2\,400$ L", r"$2\,616$ L", 3.4 / 2616, r"$+216$ L"),
    notes(0, -1.75, [(r"$t = \dfrac{216}{2\,400} = 0{,}09 = 9\ \%$", "noteV")]))
DONNEES["x7"] = {"depart": 2400, "arrivee": 2616, "ecart": 216}

FIGURES["x8_corrige"] = tz(
    pile([r"2026 : $2\,616$ L", r"2027 : $2\,877{,}6$ L", r"2028 : $2\,589{,}84$ L"], [r"$+10\ \%$ : $\times 1{,}1$", r"$-10\ \%$ : $\times 0{,}9$"]),
    notes(-1.7, -2.85, [(r"global : $\times 0{,}99$, soit $-1\ \%$", "noteV"), (r"$20\ \% \to 22\ \%$ : $+2$ points, soit $+10\ \%$", "noteO")]))
DONNEES["x8"] = {"valeurs": (2616, 2877.6, 2589.84), "coefs": (1.1, 0.9)}

# ====================================================================== quiz 1 : proportionnalité, ratios et échelles
FIGURES["a1_corrige"] = tz(
    tab(("voyages", "prix (€)"), ("4", "10", "15"), ("6{,}80", "17", "25{,}50"), "1{,}70", w0=1.75, w=1.15),
    notes(0, -1.75, [(r"$\dfrac{6{,}80}{4} = \dfrac{17}{10} = \dfrac{25{,}50}{15} = 1{,}70$", "noteV")]))
DONNEES["a1"] = {"voyages": (4, 10, 15), "prix": (6.8, 17, 25.5), "coef": 1.7}


def f_a2(corr):
    c = [r"\addplot[courbe,domain=0:6] {4+2.5*x};"]
    if corr:
        c += [r"\fill[%s] (axis cs:0,4) circle (2.6pt);" % ORANGE,
              r"\fill[otNavy] (axis cs:1,6.5) circle (2.2pt);",
              r"\fill[otNavy] (axis cs:2,9) circle (2.2pt);",
              r"\node[anchor=north west,text=%s,align=left] at (axis cs:-0.6,-5.8) {en $0$ h, déjà $4$ € : la droite ne passe pas\\par l'origine (\,$\dfrac{6{,}50}{1} \neq \dfrac{9}{2}$\,)};" % ORANGE,
              r"\node[anchor=north west,text=otGreenDark] at (axis cs:-0.6,-13.4) {le prix n'est pas proportionnel à la durée};"]
    return axe(r"width=4.8cm, height=4.4cm, xmin=0, xmax=6.6, ymin=0, ymax=21, xtick={1,...,6}, ytick={4,8,12,16,20},"
               r"minor ytick={2,6,...,18}, grid=both, minor grid style={otRule!45,line width=.3pt},"
               r"xlabel={durée (h)}, ylabel={prix (€)}, " + LAB, c)


FIGURES["a2_enonce"] = f_a2(False)
FIGURES["a2_corrige"] = f_a2(True)
DONNEES["a2"] = {"fixe": 4, "par_heure": 2.5}

FIGURES["a3_corrige"] = tz(pile([r"$6$ stylos : $8{,}70$ €", r"$1$ stylo : $1{,}45$ €", r"$14$ stylos : $20{,}30$ €"],
                                [r"$\div 6$", r"$\times 14$"]))
DONNEES["a3"] = {"n1": 6, "p1": 8.7, "u": 1.45, "n2": 14, "p2": 20.3}


def f_a4():
    s, _ = tableau((.85, 3.1, 5.3), 6.1, ["sur le plan", "en réalité (cm)", "en réalité"],
                   [[r"$3$ cm", r"$3 \times 200 = 600$", r"$6$ m"],
                    [r"$6$ cm", r"$150\,000$", r"$1{,}5$ km"],
                    [r"$9$ cm", r"$9 \times 20 = 180$", r"$1{,}8$ m"],
                    [r"$2{,}5$ cm", r"$2\,500\,000$", r"$25$ km"]],
                   [.6] * 4, [["otInk", "otInk", V]] * 4)
    return tz(s)


FIGURES["a4_corrige"] = f_a4()
DONNEES["a4"] = {"lignes": [(3, 200, 600), (6, 25000, 150000), (9, 20, 180), (2.5, 1000000, 2500000)]}

FIGURES["a5_corrige"] = tz(_barre(7, [(3, "otSky"), (4, "otOrange!25")], W=6.3, haut=r"$91$ € : $7$ parts de $13$ €",
                                  bas=[(0, 3, r"Lina : $3 \times 13 = 39$ €", V), (3, 7, r"Hugo : $4 \times 13 = 52$ €", V)]))
DONNEES["a5"] = {"total": 91, "parts": (3, 4), "part": 13}

# ====================================================================== quiz 2 : pourcentages et coefficient multiplicateur
FIGURES["b1_corrige"] = tz(_barre(20, [(7, "otGreen!45")], W=6.0, haut=r"$360$ : $20$ parts de $18$ ($5\ \%$ chacune)",
                                  bas=[(0, 7, r"$35\ \%$ : $7 \times 18 = 126$", V)]))
DONNEES["b1"] = {"total": 360, "parts": 20, "pris": 7}

FIGURES["b2_corrige"] = tz(chaine(("$100$ €", "$94$ €"), ("!$-6\\ \\%$ : $\\times 0{,}94$",), vert_fin=True, dx=4.0),
                           notes(-.9, -.75, [(r"coefficient : $1 - \dfrac{6}{100} = 0{,}94$", "noteV")]))
DONNEES["b2"] = {"t": 6, "coef": 0.94}

FIGURES["b3_corrige"] = tz(_barre(8, [(3, "otGreen!45")], W=6.0, haut=r"$64$ membres : $8$ groupes de $8$",
                                  bas=[(0, 3, r"$24$ hommes : $\dfrac{3}{8} = 37{,}5\ \%$", V)]))
DONNEES["b3"] = {"total": 64, "hommes": 24, "groupes": 8}


def f_b4():
    s = chaine(("$525$ €", "$588$ €"), ("$+12\\ \\%$ : $\\times 1{,}12$",), retour="!$\\div 1{,}12$", dx=4.2)
    s[0] = s[0].replace("[valeur]", "[valeurV]")
    s += notes(-.9, -1.75, [(r"et non $588 \times 0{,}88 = 517{,}44$ €", "noteO")])
    return tz(s)


FIGURES["b4_corrige"] = f_b4()
DONNEES["b4"] = {"depart": 525, "coef": 1.12, "final": 588}


def f_b5():
    s, _ = tableau((1.35, 4.1), 5.4, ["évolution", "coefficient"],
                   [[r"baisse de $45\ \%$", r"$\times 0{,}55$"],
                    [r"hausse de $40\ \%$", r"$\times 1{,}4$"],
                    [r"baisse de $5\ \%$", r"$\times 0{,}95$"],
                    [r"baisse de $18\ \%$", r"$\times 0{,}82$"]],
                   [.6] * 4, [["otInk", V]] * 4)
    s += notes(0, -3.0, [(r"$50 \times 0{,}82 = 41$ €", "noteV"), (r"$63 \div 0{,}9 = 70$ €, et non $69{,}30$ €", "noteO")])
    return tz(s)


FIGURES["b5_corrige"] = f_b5()
DONNEES["b5"] = {"lignes": [(45, 0.55), (-40, 1.4), (5, 0.95), (18, 0.82)]}

# ====================================================================== quiz 3 : évolutions
FIGURES["c1_corrige"] = tz(
    evolution(25, 29.5, "avant", "après", r"$25$ €", r"$29{,}50$ €", 3.4 / 29.5, r"$+4{,}50$ €"),
    notes(0, -1.75, [(r"$t = \dfrac{4{,}50}{25} = 0{,}18 = +18\ \%$", "noteV")]))
DONNEES["c1"] = {"depart": 25, "arrivee": 29.5}

FIGURES["c2_corrige"] = tz(chaine(("$100$", "$150$", "$75$"), ("$\\times 1{,}5$", "$\\times 0{,}5$"),
                                  glob="$\\times 0{,}75$ : baisse de $25\\ \\%$", vert_fin=True, dx=2.35))
DONNEES["c2"] = {"valeurs": (100, 150, 75)}

FIGURES["c3_corrige"] = tz(
    evolution(3200, 2816, "avant", "après", r"$3\,200$", r"$2\,816$", 3.4 / 3200, r"$-384$"),
    notes(0, -1.75, [(r"$t = \dfrac{-384}{3\,200} = -0{,}12$ : baisse de $12\ \%$", "noteV")]))
DONNEES["c3"] = {"depart": 3200, "arrivee": 2816}

FIGURES["c4_corrige"] = tz(chaine(("$88$ €", "$110$ €", "$88$ €"), ("$\\times 1{,}25$", "$\\times 0{,}8$"),
                                  glob="$\\times 1$ : retour au prix de départ", vert_fin=True, dx=2.35))
DONNEES["c4"] = {"valeurs": (88, 110, 88)}


def f_c5():
    O = ORANGE
    s, _ = tableau((1.15, 3.35, 5.1), 5.9, ["évolutions", "coefficient", "bilan"],
                   [[r"$+5\ \%$, $+5\ \%$", r"$1{,}05 \times 1{,}05$", r"$+10{,}25\ \%$"],
                    [r"$-25\ \%$, $+25\ \%$", r"$0{,}75 \times 1{,}25$", r"$-6{,}25\ \%$"],
                    [r"$50 \to 35$", r"$\dfrac{35}{50} = 0{,}7$", r"$-30\ \%$"],
                    [r"double", r"$\times 2$", r"$+100\ \%$"]],
                   [.6, .6, .85, .6], [["otInk", "otInk", V]] * 4)
    s += notes(0, -3.25, [(r"$8\ \% \to 10\ \%$ : $+2$ points, soit $+25\ \%$", "noteO")])
    return tz(s)


FIGURES["c5_corrige"] = f_c5()
DONNEES["c5"] = {"lignes": [((1.05, 1.05), 10.25), ((0.75, 1.25), -6.25), ((0.7,), -30), ((2,), 100)]}
