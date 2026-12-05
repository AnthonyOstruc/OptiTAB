# -*- coding: utf-8 -*-
r"""Figures du quiz « Proportionnalité et pourcentages » (4e, notion 257).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : bleu marine = données, orange = opérations et pièges,
vert foncé = éléments de réponse (corrigés seulement). Tableaux de proportionnalité avec flèches, coefficients
multiplicateurs, barre de pourcentage, graphique du taxi, plan de l'enclos. Figures d'énoncé et du contexte sans
vert ; largeur ≤ 7 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig257_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
figure, axe, LAB, tableau_coef, chaine = _cours.figure, _cours.axe, _cours.LAB, _cours.tableau, _cours.chaine
_colonnes, _aller_retour, _ajoute, _barre, _f = _cours._colonnes, _cours._aller_retour, _cours._ajoute, _cours._barre, _cours._f
VERT, ORANGE = _cours.VERT, _cours.ORANGE   # otGreenDark, otOrange!85!black
f = _f

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cel/.style={text=otInk,inner sep=1pt},
  tabT/.style={otNavy,line width=.6pt},
}
"""

FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *[c for c in corps if c], r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.55):
    """lignes : (texte, style) l'une sous l'autre."""
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


def tableau(lignes, larg, h=.6, verts=(), oranges=()):
    """Tableau : première ligne en en-tête (fond bleu clair) ; cases « verts » en vert, « oranges » en orange."""
    xs = [0.0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = []
    for i, lig in enumerate(lignes):
        for j, t in enumerate(lig):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            st = "cel"
            if (i, j) in verts:
                s.append(r"\fill[otGreen!14] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = "cel,text=otGreenDark"
            elif (i, j) in oranges:
                st = "cel,text=otOrange!85!black"
            elif i == 0:
                s.append(r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = "cel,text=otNavy"
            if t:
                s.append(r"\node[%s] at (%s,%s) {%s};" % (st, f((x0 + x1) / 2), f((y0 + y1) / 2), t))
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s.append(r"\draw[tabT] (0,%s) -- (%s,%s);" % (f(-h * i), f(xs[-1]), f(-h * i)))
    for x in xs:
        s.append(r"\draw[tabT] (%s,0) -- (%s,%s);" % (f(x), f(x), f(bas)))
    return "\n".join(s), xs[-1], bas


# ================================================================== épreuve : la sortie au parc animalier
DONNEES["contexte"] = [(12, 102), (20, 170), (30, 255)]
FIGURES["x_contexte"] = _colonnes(("nombre d'élèves", "prix (€)"), [(str(a), str(b)) for a, b in DONNEES["contexte"]], w0=3.2, w=1.2)
FIGURES["x1_corrige"] = _ajoute(
    tableau_coef(("élèves", "prix (€)"), ("12", "20", "30"), ("102", "170", "255"), "8{,}5", vert=True, w0=1.9, w=1.15),
    r"\node[anchor=north west,text=%s] at (0,-1.75) {$102 \div 12 = 170 \div 20 = 255 \div 30 = 8{,}5$};" % VERT,
    r"\node[anchor=north west,text=%s] at (0,-2.3) {$8{,}5$ € par élève : le prix d'un billet};" % VERT)
FIGURES["x2_corrige"] = _colonnes(("élèves", "prix (€)"), [("1", r"8{,}5"), ("54", "459")], [(0, 1, r"\times 54")], vertes={(1, 1)}, w0=1.8,
                                  bas=r"contrôle : $255 + 170 + 34 = 459$")
FIGURES["x3_corrige"] = _ajoute(
    figure(chaine((r"$459$ €", r"$367{,}20$ €"), (r"!$-20\ \%$ : $\times 0{,}8$",), vert_fin=True, dx=4.2)),
    r"\node[anchor=north west,text=otInk] at (-.9,-.75) {réduction : $0{,}2 \times 459 = 91{,}80$ €};",
    r"\node[anchor=north west,text=%s] at (-.9,-1.3) {$459 - 91{,}80 = 367{,}20$ €};" % VERT)
FIGURES["x4_corrige"] = _ajoute(
    _aller_retour(r"$459$ €", r"$367{,}20$ €", r"$\times 0{,}8$", r"$\div 0{,}8$"),
    r"\node[anchor=north west,text=%s] at (-.9,-1.75) {mais $367{,}20 \times 1{,}2 = 440{,}64$ € $\neq 459$ €};" % ORANGE)
DONNEES["x5"] = {"echelle": 300000, "carte": 21, "km": 63}
FIGURES["x5_corrige"] = _colonnes(("carte (cm)", "réel (cm)"), [("1", r"300\,000"), ("21", r"6\,300\,000")], [(0, 1, r"\times 21")],
                                  vertes={(1, 1)}, w0=2.2, w=2.1, bas=r"$6\,300\,000$ cm $= 63\,000$ m $= 63$ km")


def enclos():
    L, l = 3.5, 2.0
    s = [r"\draw[otNavy,line width=1pt,fill=otSky!60] (0,0) rectangle (%s,%s);" % (f(L), f(l)),
         r"\node[text=otNavy,pt] at (%s,%s) {enclos};" % (f(L / 2), f(l / 2)),
         r"\node[anchor=north,text=otInk] at (%s,-.12) {$3{,}5$ cm $\to$ \textcolor{otGreenDark}{$70$ m}};" % f(L / 2),
         r"\node[anchor=west,text=otInk] at (%s,%s) {$2$ cm $\to$ \textcolor{otGreenDark}{$40$ m}};" % (f(L + .15), f(l / 2)),
         notes(-.1, -.75, [(r"aire : $70 \times 40 = 2\,800$ m²", "noteV"),
                           (r"et non $7$ cm² $\times 2\,000$", "noteO")])]
    return tz(*s)


DONNEES["x6"] = {"plan": (3.5, 2), "echelle": 2000, "reel_m": (70, 40), "aire": 2800}
FIGURES["x6_corrige"] = enclos()
FIGURES["x7_corrige"] = _colonnes(("durée (h)", "distance (km)"), [(r"0{,}9", "63"), ("1", "70")], [(0, 1, r"\div 0{,}9")], vertes={(1, 1)}, w0=2.6,
                                  bas=r"$54$ min $= 0{,}9$ h ; $63 \div 0{,}9 = 70$ km/h")
FIGURES["x8_corrige"] = _ajoute(
    _colonnes(("distance (km)", "durée (min)"), [("60", "60"), ("3", "3"), ("63", "63")], vertes={(1, 2)}, w0=2.6, w=1.15,
              bas=r"$0{,}05$ h $= 0{,}05 \times 60$ min $= 3$ min"),
    r"\node[anchor=north west,text=%s] at (0,-2.1) {donc $1{,}05$ h $= 1$ h $3$ min};" % VERT)

# ================================================================== quiz 1 : reconnaître, quatrième proportionnelle
DONNEES["a1"] = [((6, 15, 21), True), ((8, 20, 30), False), ((7, 13, 17), False), ((2, 5, 8), False)]
_t, _w, _b = tableau([["2e ligne", "quotients par $4$, $10$, $14$", "?"],
                      ["$6$ ; $15$ ; $21$", r"$1{,}5$ ; $1{,}5$ ; $1{,}5$", "oui"],
                      ["$8$ ; $20$ ; $30$", r"$2$ ; $2$ ; $\approx 2{,}14$", "non"],
                      ["$7$ ; $13$ ; $17$", r"$1{,}75$ ; $1{,}3$ ; $\approx 1{,}21$", "non"],
                      ["$2$ ; $5$ ; $8$", r"$0{,}5$ ; $0{,}5$ ; $\approx 0{,}57$", "non"]],
                     [2.0, 3.6, .9], h=.62, verts={(1, 0), (1, 1), (1, 2)}, oranges={(i, 2) for i in range(2, 5)})
FIGURES["a1_corrige"] = tz(_t)


def taxi(corr):
    c = [r"\addplot[%s,line width=1.35pt,domain=0:10] {1.5*x+4};" % ("otOrange!85!black" if corr else "otNavy"),
         r"\fill[otNavy] (axis cs:2,7) circle (2.2pt);", r"\fill[otNavy] (axis cs:6,13) circle (2.2pt);"]
    if corr:
        c += [r"\fill[otOrange!85!black] (axis cs:0,4) circle (2.6pt);",
              ]
    fig = axe(r"name=ax, width=6.4cm, height=5.4cm, xmin=0, xmax=10.8, ymin=0, ymax=21, xtick={2,4,...,10}, ytick={4,8,...,20},"
              r"xlabel={distance (km)}, ylabel={prix (€)}," + LAB, c)
    if corr:
        fig = _ajoute(fig, r"\node[anchor=north west,text=otOrange!85!black] at ([yshift=-26pt]ax.south west) {pour $0$ km, on paie déjà $4$ € (point orange)};",
                      r"\node[anchor=north west,text=otGreenDark] at ([yshift=-42pt]ax.south west) {la droite ne passe pas par l'origine :};",
                      r"\node[anchor=north west,text=otGreenDark] at ([yshift=-58pt]ax.south west) {le prix n'est pas proportionnel};")
    return fig


DONNEES["a2"] = {"fixe": 4, "par_km": 1.5, "points": [(2, 7), (6, 13)]}
FIGURES["a2"] = taxi(False)
FIGURES["a2_corrige"] = taxi(True)
FIGURES["a3_corrige"] = _colonnes(("stylos", "prix (€)"), [("7", r"9{,}80"), ("1", r"1{,}40"), ("12", r"16{,}80")], [(0, 1, ": 7"), (1, 2, r"\times 12")],
                                  vertes={(1, 2)}, w0=1.8)
FIGURES["a4_corrige"] = _colonnes(("personnes", "farine (g)"), [("6", "250"), ("15", "625")], vertes={(1, 1)}, w0=2.2, w=1.4,
                                  bas=r"$6 \times ? = 15 \times 250 = 3\,750$, donc $? = 625$ g")
DONNEES["a5"] = [(5, 14), (20, 56), (25, 70), (10, 28), (7, 19.6)]
FIGURES["a5_corrige"] = _colonnes(("1re ligne", "2e ligne"), [(str(a), str(b).replace(".", "{,}")) for a, b in DONNEES["a5"]],
                                  vertes={(1, 2), (1, 3), (1, 4)}, w0=1.7, w=1.0,
                                  bas=r"coefficient : $14 \div 5 = 2{,}8$ ; $7 \times 2{,}8 = 19{,}6$")

# ================================================================== quiz 2 : pourcentages


def barre45():
    L, H, n = 6.0, .7, 20
    u = L / n
    s = [r"\fill[otGreen!35] (0,0) rectangle (%s,%s);" % (f(9 * u), f(H)),
         r"\fill[otSky] (%s,0) rectangle (%s,%s);" % (f(9 * u), f(L), f(H)),
         r"\draw[otNavy,line width=.8pt] (0,0) rectangle (%s,%s);" % (f(L), f(H))]
    for k in range(1, n):
        s.append(r"\draw[otNavy!45,line width=.4pt] (%s,0) -- (%s,%s);" % (f(k * u), f(k * u), f(H)))
    s += [r"\draw[accol] (0,%s) -- (%s,%s);" % (f(H + .12), f(L), f(H + .12)),
          r"\node[anchor=south] at (%s,%s) {$100\ \%%$ : $220$ €};" % (f(L / 2), f(H + .42)),
          r"\draw[accolV] (%s,-.12) -- (0,-.12);" % f(9 * u),
          r"\node[anchor=north,text=otGreenDark] at (%s,-.42) {$45\ \%%$ : $0{,}45 \times 220 = 99$ €};" % f(4.5 * u + .6),
          r"\node[anchor=north west,text=otMuted,pt] at (0,-1.05) {une case $= 5\ \%$ $= 11$ € ; $9$ cases $= 99$ €};"]
    return tz(*s)


FIGURES["b1_corrige"] = barre45()
FIGURES["b2_corrige"] = _ajoute(
    figure(chaine((r"$35$ €", r"$39{,}90$ €"), (r"!$+14\ \%$ : $\times 1{,}14$",), vert_fin=True, dx=4.2)),
    r"\node[anchor=north west,text=otInk] at (-.9,-.75) {hausse : $0{,}14 \times 35 = 4{,}90$ €};",
    r"\node[anchor=north west,text=%s] at (-.9,-1.3) {$35 + 4{,}90 = 39{,}90$ €};" % VERT)
FIGURES["b3_corrige"] = _colonnes(("places", "pourcentage"), [("240", "100"), ("72", "30")], [(0, 1, r"\times 0{,}3")], vertes={(1, 1)}, w0=2.4,
                                  bas=r"$72 \div 240 = 0{,}3 = \dfrac{30}{100}$")
DONNEES["b4"] = [("+", 3, "1{,}03"), ("-", 3, "0{,}97"), ("+", 70, "1{,}7"), ("-", 70, "0{,}3")]
_t, _w, _b = tableau([["évolution", "calcul", "coefficient"]]
                     + [[r"$%s%d\ \%%$" % (sg, t), r"$1 %s %s$" % (sg, ("0{,}%02d" % t) if t < 10 else "0{,}%d" % (t // 10)), "$%s$" % c]
                        for sg, t, c in DONNEES["b4"]],
                     [1.9, 2.0, 1.8], h=.62, verts={(i, 2) for i in range(1, 5)})
FIGURES["b4_corrige"] = tz(_t, notes(0, _b - .2, [(r"plus grand que $1$ : hausse", "noteN"), (r"plus petit que $1$ : baisse", "noteN")]))
FIGURES["b5_corrige"] = _ajoute(
    _colonnes(("pourcentage", "prix (€)"), [("65", "91"), ("100", "140")], vertes={(1, 1)}, w0=2.4, w=1.4,
              bas=r"$? = 91 \times 100 \div 65 = 140$ € ; réduction $49$ €"),
    r"\node[anchor=north west,text=%s] at (0,-2.12) {et non $91 \times 1{,}35 = 122{,}85$ €};" % ORANGE)

# ================================================================== quiz 3 : échelles et vitesse
FIGURES["c1_corrige"] = _colonnes(("plan (cm)", "réel (cm)"), [("1", "40"), (r"4{,}6", "184")], [(0, 1, r"\times 4{,}6")], vertes={(1, 1)}, w0=2.2,
                                  bas=r"$184$ cm $= 1{,}84$ m")
FIGURES["c2_corrige"] = _colonnes(("plan (cm)", "réel (cm)"), [("7", r"3\,500"), ("1", "500")], [(0, 1, ": 7")], vertes={(1, 1)}, w0=2.2, w=1.5,
                                  bas=r"$35$ m $= 3\,500$ cm ; $\dfrac{7}{3\,500} = \dfrac{1}{500}$")
FIGURES["c3_corrige"] = _colonnes(("durée (h)", "distance (km)"), [("1", "240"), (r"2{,}75", "660")], [(0, 1, r"\times 2{,}75")], vertes={(1, 1)},
                                  w0=2.6, bas=r"$45$ min $= 0{,}75$ h, donc $2$ h $45$ min $= 2{,}75$ h")
FIGURES["c4_corrige"] = _colonnes(("durée (h)", "distance (km)"), [(r"1{,}5", "42"), ("1", "28")], [(0, 1, r": 1{,}5")], vertes={(1, 1)},
                                  w0=2.6, bas=r"$30$ min $= 0{,}5$ h ; $v = 28$ km/h")
DONNEES["c5"] = [("45 min", 0.75, 60), ("1 h 24 min", 1.4, 112), ("2 h 30 min", 2.5, 200)]
_t, _w, _b = tableau([["durée", "en heures", "distance"]]
                     + [[r"$%s$" % d.replace(" ", r"\ ").replace("min", r"\text{min}").replace("h", r"\text{h}"),
                         "$%s$" % str(h).replace(".", "{,}"), "$%d$ km" % k] for d, h, k in DONNEES["c5"]],
                     [1.9, 1.6, 1.7], h=.62, verts={(1, 2), (2, 2), (3, 0)})
FIGURES["c5_corrige"] = tz(_t, notes(0, _b - .2, [(r"$d = 80 \times t$, avec $t$ en heures", "noteN"),
                                                  (r"$2{,}5$ h $= 2$ h $30$ min, pas $2$ h $50$ min", "noteO")]))
