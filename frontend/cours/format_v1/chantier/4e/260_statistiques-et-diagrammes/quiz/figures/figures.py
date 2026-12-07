# -*- coding: utf-8 -*-
r"""Figures du quiz « Statistiques et diagrammes » (4e, notion 260).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : données en bleu marine, pièges en orange, éléments de
réponse des corrigés en vert. Diagramme en bâtons du club de tir à l'arc, tableaux d'effectifs, séries rangées,
droites graduées, diagrammes circulaires, diagramme en barres des fruits, axe coupé. Figures d'énoncé et du
contexte sans vert ; largeur ≤ 7 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig260_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
barres, serie, rangs_tableau, num = _cours.barres, _cours.serie, _cours.rangs_tableau, _cours.num
VERT, ORANGE = "otGreenDark", "otOrange!85!black"

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cel/.style={text=otInk,inner sep=1pt,text height=1.6ex,text depth=.3ex,font=\fontsize{9.5}{11}\selectfont},
  tabT/.style={otNavy,line width=.6pt},
}
"""

FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def f(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


def tz(*corps):
    out = []
    for c in corps:
        if isinstance(c, (list, tuple)):
            out.extend(c)
        elif c:
            out.append(c)
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *out, r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.55):
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


def tableau(lignes, larg, h=.6, verts=(), oranges=(), entete_col=False):
    """Tableau : la première ligne (et la première colonne si entete_col) sur fond bleu clair."""
    xs = [0.0]
    for w in larg:
        xs.append(xs[-1] + w)
    hs = [h] * len(lignes) if not isinstance(h, (list, tuple)) else list(h)
    ys = [0.0]
    for hh in hs:
        ys.append(ys[-1] - hh)
    s = []
    for i, lig in enumerate(lignes):
        for j, t in enumerate(lig):
            x0, x1, y0, y1 = xs[j], xs[j + 1], ys[i], ys[i + 1]
            st = "cel"
            if (i, j) in verts:
                s.append(r"\fill[otGreen!14] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = "cel,text=otGreenDark"
            elif (i, j) in oranges:
                st = "cel,text=otOrange!85!black"
            elif i == 0 or (entete_col and j == 0):
                s.append(r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = "cel,text=otNavy"
            if t:
                s.append(r"\node[%s] at (%s,%s) {%s};" % (st, f((x0 + x1) / 2), f((y0 + y1) / 2), t))
    for y in ys:
        s.append(r"\draw[tabT] (0,%s) -- (%s,%s);" % (f(y), f(xs[-1]), f(y)))
    for x in xs:
        s.append(r"\draw[tabT] (%s,0) -- (%s,%s);" % (f(x), f(x), f(ys[-1])))
    return "\n".join(s), xs[-1], ys[-1]


def disque(secteurs, r=1.45, depart=90):
    """secteurs : liste (angle, remplissage, étiquette, ancre, rayon de l'étiquette) ; sens des aiguilles d'une montre."""
    s = []
    a = depart
    for ang, coul, lab, anc, rl in secteurs:
        b = a - ang
        s.append(r"\fill[%s] (0,0) -- (%s:%s) arc[start angle=%s,end angle=%s,radius=%s] -- cycle;" % (coul, f(a), f(r), f(a), f(b), f(r)))
        a = b
    a = depart
    for ang, *_ in secteurs:
        s.append(r"\draw[white,line width=1.2pt] (0,0) -- (%s:%s);" % (f(a), f(r)))
        a -= ang
    s.append(r"\draw[otNavy,line width=.8pt] (0,0) circle (%s);" % f(r))
    a = depart
    for ang, coul, lab, anc, rl in secteurs:
        m = a - ang / 2
        if lab:
            s.append(r"\node[txt,align=center%s] at (%s:%s) {%s};" % ((",anchor=" + anc) if anc else "", f(m), f(rl), lab))
        a -= ang
    return s


# ================================================================== épreuve : le club de tir à l'arc
DONNEES["arc"] = ([6, 7, 8, 9, 10], [2, 3, 5, 8, 7])
_V, _E = DONNEES["arc"]
_ARC = dict(ymax=9, pas=1, unite=.36, dx=1.2, larg=.1, titre_x="nombre de flèches dans le cœur", titre_y="nombre d'archers")


def arc(**k):
    opts = dict(_ARC)
    opts.update(k)
    return barres([str(v) for v in _V], _E, opts.pop("ymax"), opts.pop("pas"), **opts)


def x_bas(i):
    return (i + .7) * _ARC["dx"]


FIGURES["x_contexte"] = tz(arc())
FIGURES["x1_corrige"] = tz(arc(valeurs="tous"),
                           notes(-.3, -1.05, [(r"$N = 2 + 3 + 5 + 8 + 7 = 25$ archers", "noteV")]))
FIGURES["x2_corrige"] = tz(arc(vert=(4,), valeurs="vert"),
                           notes(-.3, -1.05, [(r"valeur $10$ : $7$ archers sur $25$", "noteN"),
                                              (r"$\dfrac{7}{25} = 0{,}28 = 28\ \%$", "noteV")]))

_t, _w, _b = tableau([["valeur", "effectif", r"valeur $\times$ effectif"]]
                     + [[r"$%d$" % v, r"$%d$" % e, r"$%d \times %d = %d$" % (v, e, v * e)] for v, e in zip(_V, _E)]
                     + [["total", r"$25$", r"$215$"]],
                     [1.5, 1.5, 3.0], h=.55, verts={(6, 1), (6, 2)})
FIGURES["x3_corrige"] = tz(_t, notes(0, _b - .2, [(r"moyenne : $215 \div 25 = 8{,}6$ flèches", "noteV")]))

FIGURES["x4_corrige"] = tz(rangs_tableau(_V, _E, (13,), r"13\textsuperscript{e} valeur : médiane $= 9$", w=1.1,
                                         unite_val="flèches"),
                           notes(-1.2, -2.25, [(r"$N = 25$ : rang $\dfrac{25 + 1}{2} = 13$", "noteN")]))

FIGURES["x5_corrige"] = tz(
    arc(vert=(0, 4), titre_x=""),
    r"\draw[otGreenDark,line width=.9pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (%s,-.62) -- (%s,-.62);" % (f(x_bas(0)), f(x_bas(4))),
    r"\node[txt,text=otGreenDark,anchor=north] at (%s,-.74) {étendue $= 10 - 6 = 4$ flèches};" % f((x_bas(0) + x_bas(4)) / 2),
    notes(-.3, -1.25, [(r"plus petite valeur $6$, plus grande valeur $10$", "noteN"),
                       (r"pas $8 - 2$ : $2$ et $8$ sont des effectifs", "noteO")]))

DONNEES["angles"] = [e * 360 / 25 for e in _E]   # 28,8 ; 43,2 ; 72 ; 115,2 ; 100,8
_c = ["otNavy!15", "otNavy!28", "otNavy!42", "otNavy!56"]
FIGURES["x6_corrige"] = tz(
    disque([(DONNEES["angles"][i], _c[i], r"$%d$" % _V[i], None, 1.75) for i in range(4)]
           + [(DONNEES["angles"][4], "otGreen!55", r"\textcolor{otGreenDark}{$10$ : $100{,}8^\circ$}", "south east", 1.55)]),
    notes(-1.6, -1.95, [(r"un archer : $360^\circ \div 25 = 14{,}4^\circ$", "noteN"),
                        (r"$7$ archers : $7 \times 14{,}4^\circ = 100{,}8^\circ$", "noteV")]))

FIGURES["x7_corrige"] = tz(arc(vert=(3, 4), valeurs="vert"),
                           notes(-.3, -1.05, [(r"au moins $9$ : $8 + 7 = 15$ archers, $15 \div 25 = 60\ \%$", "noteV"),
                                              (r"valeur $6$ : $2 \times 14{,}4^\circ = 28{,}8^\circ$", "noteV"),
                                              (r"axe vertical gradué à partir de $0$", "noteN")], dy=.6))

_t, _w, _b = tableau([["", "moyenne", "étendue"],
                      ["notre club", r"$8{,}6$", r"$4$"],
                      ["club voisin", r"$8{,}7$", r"$9$"]],
                     [2.0, 1.7, 1.7], h=.6, verts={(1, 2), (2, 2)}, entete_col=True)
FIGURES["x8_corrige"] = tz(_t, notes(0, _b - .2, [(r"position : moyennes presque égales", "noteN"),
                                                  (r"dispersion : $4 < 9$, notre club est plus régulier", "noteV")]))

# ================================================================== quiz 1 : effectifs, fréquences, moyenne
DONNEES["passagers"] = ([1, 2, 3, 4, 5], [9, 7, 6, 4, 2])
_t, _w, _b = tableau([["passagers"] + [r"$%d$" % v for v in DONNEES["passagers"][0]] + ["total"],
                      ["voitures"] + [r"$%d$" % e for e in DONNEES["passagers"][1]] + [r"$28$"]],
                     [1.75] + [.7] * 5 + [1.1], h=.6, verts={(1, 6)}, entete_col=True)
FIGURES["a1_corrige"] = tz(_t, notes(0, _b - .2, [(r"$N = 9 + 7 + 6 + 4 + 2 = 28$ voitures", "noteV"),
                                                  (r"et non $1 + 2 + 3 + 4 + 5 = 15$ (les valeurs)", "noteO")]))

_cs = .42
_cases = []
for k in range(25):
    i, j = k % 5, k // 5
    fond = "otGreen!45" if k < 11 else "white"
    _cases.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,%s) rectangle ++(%s,%s);" % (fond, f(i * _cs), f(-j * _cs), f(_cs), f(-_cs)))
FIGURES["a2_corrige"] = tz(_cases, notes(2.45, .05, [(r"$11$ cases sur $25$", "noteN"),
                                                     (r"$\dfrac{11}{25} = \dfrac{44}{100} = 44\ \%$", "noteV")], dy=.7))

_t, _w, _b = tableau([["effectifs", "fréquence", "pourcentage"],
                      [r"$9$ sur $36$", r"$\dfrac{9}{36} = 0{,}25$", r"$25\ \%$"],
                      [r"$3$ sur $20$", r"$\dfrac{3}{20} = 0{,}15$", r"$15\ \%$"],
                      [r"$18$ sur $24$", r"$\dfrac{18}{24} = 0{,}75$", r"$75\ \%$"],
                      [r"$7$ sur $35$", r"$\dfrac{7}{35} = 0{,}2$", r"$20\ \%$"]],
                     [1.9, 2.5, 2.2], h=[.6, .85, .85, .85, .85], verts={(i, 2) for i in range(1, 5)})
FIGURES["a3_corrige"] = tz(_t, notes(0, _b - .2, [(r"pourcentage $=$ fréquence $\times 100$", "noteN")]))

DONNEES["notes_ines"] = [(16, 3), (7, 2), (10, 1)]
_t, _w, _b = tableau([["note", "coefficient", "note $\\times$ coefficient"]]
                     + [[r"$%d$" % n, r"$%d$" % c, r"$%d$" % (n * c)] for n, c in DONNEES["notes_ines"]]
                     + [["total", r"$6$", r"$72$"]],
                     [1.3, 1.8, 2.9], h=.55, verts={(4, 1), (4, 2)})
FIGURES["a4_corrige"] = tz(_t, notes(0, _b - .2, [(r"moyenne : $72 \div 6 = 12$", "noteV")]))

_bw = .95
_bx = []
for i in range(4):
    _bx.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (%s,0) rectangle (%s,.6);" % (f(i * _bw), f((i + 1) * _bw)))
    _bx.append(r"\node[cel] at (%s,.3) {$13$};" % f((i + .5) * _bw))
_bx += [
    r"\filldraw[fill=otGreen!25,draw=otGreenDark,line width=.7pt] (%s,0) rectangle (%s,.6);" % (f(4 * _bw), f(5 * _bw + .3)),
    r"\node[cel,text=otGreenDark] at (%s,.3) {$18$};" % f(4.5 * _bw + .15),
    r"\draw[decorate,decoration={brace,amplitude=5pt},otNavy,line width=.7pt] (0,.72) -- (%s,.72);" % f(4 * _bw),
    r"\node[anchor=south,text=otInk] at (%s,.95) {somme : $13 \times 4 = 52$};" % f(2 * _bw),
    r"\draw[decorate,decoration={brace,amplitude=5pt,mirror},otGreenDark,line width=.7pt] (0,-.12) -- (%s,-.12);" % f(5 * _bw + .3),
    r"\node[anchor=north,text=otGreenDark] at (%s,-.35) {$\dfrac{52 + 18}{5} = \dfrac{70}{5} = 14$};" % f(2.5 * _bw + .15),
]
FIGURES["a5_corrige"] = tz(_bx, notes(0, -1.45, [(r"$+2$ par note : $+8$ sur la somme, $+2$ de moyenne", "noteV"),
                                                 (r"pas $\dfrac{13 + 18}{2} = 15{,}5$", "noteO")], dy=.6))

# ================================================================== quiz 2 : médiane et étendue
DONNEES["points"] = [17, 8, 11, 10, 20, 10, 13]
FIGURES["b1_corrige"] = tz(serie(sorted(DONNEES["points"]), (3,), r"$N = 7$ : 4\textsuperscript{e} valeur, médiane $= 11$", w=.72))

DONNEES["livres"] = [3, 5, 8, 10, 13, 20]
FIGURES["b2_corrige"] = tz(serie(DONNEES["livres"], (2, 3), r"$N = 6$ : médiane $= \dfrac{8 + 10}{2} = 9$", w=.72))

DONNEES["temperatures"] = [-2, 5, 3, -4, 6, 1]
_u3 = .48
_X = lambda v: (v + 5) * _u3
_t3 = [r"\draw[axeS,-{Stealth[length=2mm]}] (0,0) -- (%s,0);" % f(_X(7.6))]
for k in range(-5, 8):
    _t3.append(r"\draw[axeS] (%s,-.07) -- (%s,.07);" % (f(_X(k)), f(_X(k))))
    _t3.append(r"\node[petit,anchor=north] at (%s,-.12) {$%d$};" % (f(_X(k)), k))
_t3.append(r"\node[petit,anchor=west] at (%s,0) {°C};" % f(_X(7.7)))
for v in DONNEES["temperatures"]:
    c = "otGreenDark" if v in (-4, 6) else "otNavy"
    _t3.append(r"\fill[%s] (%s,0) circle (2.6pt);" % (c, f(_X(v))))
_t3 += [
    r"\draw[otGreenDark,line width=.9pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (%s,.55) -- (%s,.55);" % (f(_X(-4)), f(_X(6))),
    r"\node[txt,text=otGreenDark,anchor=south] at (%s,.68) {étendue $= 6 - (-4) = 10$ °C};" % f(_X(1)),
]
FIGURES["b3_corrige"] = tz(_t3, notes(0, -.65, [(r"la plus petite valeur est $-4$, pas $-2$", "noteO")]))

DONNEES["seances"] = ([0, 1, 2, 3, 4], [3, 5, 6, 4, 3])
_t, _w, _b = tableau([["séances par semaine"] + [r"$%d$" % v for v in DONNEES["seances"][0]],
                      ["effectif"] + [r"$%d$" % e for e in DONNEES["seances"][1]]],
                     [3.3] + [.7] * 5, h=.6, entete_col=True)
FIGURES["b4"] = tz(_t)
FIGURES["b4_corrige"] = tz(rangs_tableau(*DONNEES["seances"], (11,), r"11\textsuperscript{e} valeur : médiane $= 2$ séances",
                                         w=1.05, unite_val="séances"),
                           notes(-1.3, -2.25, [(r"$N = 21$ : rang $\dfrac{21 + 1}{2} = 11$", "noteN")]))

DONNEES["trajets"] = [9, 10, 12, 13, 15, 19, 83]
_u5, _dx5, _l5 = .04, .62, .22
_b5 = []
for k in range(0, 81, 20):
    if k:
        _b5.append(r"\draw[grille] (0,%s) -- (%s,%s);" % (f(k * _u5), f(7.2 * _dx5), f(k * _u5)))
    _b5.append(r"\node[petit,anchor=east] at (-.1,%s) {%d};" % (f(k * _u5), k))
for i, v in enumerate(DONNEES["trajets"]):
    x = (i + .6) * _dx5
    st = "barreO" if v == 83 else "barre"
    _b5.append(r"\draw[%s] (%s,0) rectangle (%s,%s);" % (st, f(x - _l5), f(x + _l5), f(v * _u5)))
    _b5.append(r"\node[petit,anchor=north] at (%s,-.08) {%d};" % (f(x), v))
_W5 = 7.2 * _dx5
_b5 += [
    r"\draw[axeS] (0,0) -- (%s,0);" % f(_W5),
    r"\draw[axeS] (0,0) -- (0,%s);" % f(85 * _u5),
    r"\node[petit,anchor=south west] at (-.1,%s) {durée (min)};" % f(86 * _u5),
    r"\draw[otGreenDark,line width=1pt,dash pattern=on 4pt off 2pt] (0,%s) -- (%s,%s);" % (f(13 * _u5), f(_W5 + .1), f(13 * _u5)),
    r"\draw[otOrange!85!black,line width=1pt,dash pattern=on 4pt off 2pt] (0,%s) -- (%s,%s);" % (f(23 * _u5), f(_W5 + .1), f(23 * _u5)),
    r"\node[txt,text=otGreenDark,anchor=west] at (%s,%s) {médiane $13$};" % (f(_W5 + .15), f(13 * _u5 - .08)),
    r"\node[txt,text=otOrange!85!black,anchor=west] at (%s,%s) {moyenne $23$};" % (f(_W5 + .15), f(23 * _u5 + .08)),
]
FIGURES["b5_corrige"] = tz(_b5, notes(-.4, -.55, [(r"étendue : $83 - 9 = 74$ min", "noteV"),
                                                  (r"sans le $83$ : moyenne $78 \div 6 = 13$ min", "noteN")]))

# ================================================================== quiz 3 : diagrammes, tableur, regard critique
FIGURES["c1_corrige"] = tz(
    disque([(162, "otGreen!25",r"\textcolor{otGreenDark}{$45\ \%$}\\\textcolor{otGreenDark}{$162^\circ$}", None, .8),
            (198, "otNavy!15", r"$55\ \%$\\$198^\circ$", None, .8)], r=1.4),
    notes(1.75, .9, [(r"$100\ \% \to 360^\circ$", "noteN"),
                     (r"$1\ \% \to 3{,}6^\circ$", "noteN"),
                     (r"$45\ \% \to 45 \times 3{,}6$", "noteV"),
                     (r"$= 162^\circ$", "noteV")], dy=.55))

_uk = .17
_K = lambda m: (m - 30) * _uk
_c2 = [r"\draw[axeS,-{Stealth[length=2mm]}] (0,0) -- (%s,0);" % f(_K(64))]
for m in (30, 40, 50, 60):
    _c2.append(r"\draw[axeS] (%s,-.08) -- (%s,.08);" % (f(_K(m)), f(_K(m))))
    _c2.append(r"\node[petit,anchor=north] at (%s,-.12) {$%d$};" % (f(_K(m)), m))
_c2.append(r"\node[petit,anchor=west] at (%s,0) {kg};" % f(_K(64.2)))
for a, b, y, c in ((30, 40, .45, "otNavy"), (40, 50, 1.1, "otGreenDark"), (50, 60, .45, "otNavy")):
    _c2.append(r"\draw[%s,line width=1.6pt] (%s,%s) -- (%s,%s);" % (c, f(_K(a) + .06), f(y), f(_K(b) - .06), f(y)))
    _c2.append(r"\fill[%s] (%s,%s) circle (2.6pt);" % (c, f(_K(a) + .06), f(y)))
    _c2.append(r"\filldraw[fill=white,draw=%s,line width=1pt] (%s,%s) circle (2.4pt);" % (c, f(_K(b) - .06), f(y)))
    _c2.append(r"\node[txt,text=%s,anchor=south] at (%s,%s) {$[%d\ ;\ %d[$};" % (c, f((_K(a) + _K(b)) / 2), f(y + .15), a, b))
FIGURES["c2_corrige"] = tz(_c2, notes(-.2, -.6, [(r"point plein : $40$ est compris", "noteV"),
                                                 (r"point vide : $50$ est exclu", "noteV"),
                                                 (r"$50$ kg compte dans $[50\ ;\ 60[$", "noteN")]))

_t, _w, _b = tableau([["calcul", "formule"],
                      ["somme", r"{\ttfamily =SOMME(A2:A30)}"],
                      ["moyenne", r"{\ttfamily =MOYENNE(A2:A30)}"],
                      ["médiane", r"{\ttfamily =MEDIANE(A2:A30)}"],
                      ["étendue", r"{\ttfamily =MAX(A2:A30)-MIN(A2:A30)}"]],
                     [1.6, 5.2], h=.6, verts={(i, 1) for i in range(1, 5)})
FIGURES["c3_corrige"] = tz(_t, notes(0, _b - .2, [(r"{\ttfamily A2:A30} : de A2 à A30, soit $29$ valeurs", "noteN")]))

DONNEES["fruits"] = (["pomme", "banane", "fraise", "kiwi"], [6, 5, 7, 2])
_FR = dict(unite=.4, dx=1.4, larg=.4, titre_x="fruit préféré", titre_y="effectif", fs_etiq="petit")
FIGURES["c4"] = tz(barres(*DONNEES["fruits"], 8, 1, **_FR))
FIGURES["c4_corrige"] = tz(barres(*DONNEES["fruits"], 8, 1, vert=(2,), valeurs=True, **_FR),
                           notes(-.3, -1.05, [(r"$N = 6 + 5 + 7 + 2 = 20$ élèves", "noteN"),
                                              (r"fraise : $\dfrac{7}{20} = \dfrac{35}{100} = 35\ \%$", "noteV")]))

DONNEES["scores"] = (92, 95)
_c5 = []
_u = .5   # axe coupé : 0,5 cm par point à partir de 90
for k in range(90, 97, 2):
    y = (k - 90) * _u
    if k > 90:
        _c5.append(r"\draw[grille] (0,%s) -- (2.2,%s);" % (f(y), f(y)))
    _c5.append(r"\node[petit,anchor=east] at (-.1,%s) {%d};" % (f(y), k))
for i, (n, v) in enumerate(zip("AB", DONNEES["scores"])):
    x = .6 + i * 1.0
    _c5.append(r"\draw[barreO] (%s,0) rectangle (%s,%s);" % (f(x - .28), f(x + .28), f((v - 90) * _u)))
    _c5.append(r"\node[txt,anchor=north] at (%s,-.1) {%s};" % (f(x), n))
_c5 += [r"\draw[axeS] (0,0) -- (2.2,0);", r"\draw[axeS] (0,0) -- (0,3.2);",
        r"\node[txt,text=otOrange!85!black,anchor=south] at (1.1,3.3) {axe qui part de $90$};"]
_ox, _u2 = 4.1, 3.0 / 100
for k in range(0, 101, 25):
    y = k * _u2
    if k:
        _c5.append(r"\draw[grille] (%s,%s) -- (%s,%s);" % (f(_ox), f(y), f(_ox + 2.2), f(y)))
    _c5.append(r"\node[petit,anchor=east] at (%s,%s) {%d};" % (f(_ox - .1), f(y), k))
for i, (n, v) in enumerate(zip("AB", DONNEES["scores"])):
    x = _ox + .6 + i * 1.0
    _c5.append(r"\draw[barre] (%s,0) rectangle (%s,%s);" % (f(x - .28), f(x + .28), f(v * _u2)))
    _c5.append(r"\node[txt,anchor=north] at (%s,-.1) {%s};" % (f(x), n))
_c5 += [r"\draw[axeS] (%s,0) -- (%s,0);" % (f(_ox), f(_ox + 2.2)), r"\draw[axeS] (%s,0) -- (%s,3.2);" % (f(_ox), f(_ox)),
        r"\node[txt,text=otGreenDark,anchor=south] at (%s,3.3) {axe qui part de $0$};" % f(_ox + 1.1)]
FIGURES["c5_corrige"] = tz(_c5, notes(-.6, -.6, [(r"à gauche : B paraît $2{,}5$ fois plus haute que A", "noteO"),
                                                 (r"en réalité : $95$ contre $92$, un écart de $3$", "noteV")]))
