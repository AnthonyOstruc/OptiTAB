# -*- coding: utf-8 -*-
"""Figures du quiz « Les structures conditionnelles et la logique en Python » (notion 101).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles des organigrammes : ceux du cours (../../figures/figures.py) ; libellés « oui » / « non » à côté des
flèches, jamais dessus ; chemin suivi par le programme en vert (corrigés). Les valeurs sont calculées ici en
exécutant les fonctions des énoncés ; verif_quiz.py les recoupe.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig101_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\pgfplotsset{otSuite/.style={
  axis lines=left,
  axis line style={otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}},
  tick style={otMuted,line width=0.5pt}, major tick length=3pt, tick align=outside,
  ticklabel style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
  grid=major, grid style={otRule!75,line width=0.35pt},
  every axis x label/.style={at={(current axis.south east)},anchor=west,font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,xshift=3pt},
  every axis y label/.style={at={(current axis.north west)},anchor=south,font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,yshift=4pt},
  scale only axis, clip=false, axis on top=false,
  /pgf/number format/use comma, /pgf/number format/1000 sep={\,},
}}
\tikzset{
  ensV/.style={otGreenDark,line width=3pt,line cap=butt},
  axeN/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  grad/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted},
  condN/.style={font=\otMono\fontsize{9}{11}\selectfont,text=otInk},
  legendeV/.style={font=\otMedium\fontsize{9}{10}\selectfont,text=otGreenDark,inner sep=1.5pt},
  legende/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1.5pt},
  blocN/.style={blocGris,font=\otMono\fontsize{9.5}{11}\selectfont},
  bande/.style={draw=otNavy,fill=otNavy!7,line width=0.7pt,minimum height=11mm,align=center,inner sep=1pt,
    font=\otRegular\fontsize{9}{11}\selectfont,text=otInk},
}
"""
FIGURES = {}
POINTS = {}


# --------------------------------------------------------------- a3 : quatre conditions sur une droite graduée
def droites():
    """Chaque ligne : la condition (à gauche) et l'ensemble des x qui la vérifient (en vert) sur [0 ; 7]."""
    lignes = [
        ("not (x > 3)", [(None, 3, "]")]),
        ("x >= 2 and x < 5", [(2, 5, "[[")]),
        ("x < 2 or x >= 5", [(None, 2, "["), (5, None, "[")]),
        ("not (x < 2 or x > 5)", [(2, 5, "[]")]),
    ]
    sx, x0, T = 0.56, 5.4, [r"\begin{tikzpicture}[x=10mm,y=10mm]"]
    X = lambda v: x0 + sx * v  # noqa: E731
    for r, (cond, morceaux) in enumerate(lignes):
        y = -r * 1.05
        T.append(rf"\node[condN,anchor=east] at ({x0 - 0.35},{y}) {{{cond}}};")
        T.append(rf"\draw[axeN] ({X(-0.4)},{y}) -- ({X(7.6)},{y});")
        for v in range(0, 8):
            T.append(rf"\draw[otMuted,line width=0.5pt] ({X(v)},{y - 0.07}) -- ({X(v)},{y + 0.07});")
            T.append(rf"\node[grad,anchor=north] at ({X(v)},{y - 0.2}) {{{v}}};")
        for a, b, crochets in morceaux:
            xa = X(-0.4) if a is None else X(a)
            xb = X(7.4) if b is None else X(b)
            T.append(rf"\draw[ensV] ({xa},{y}) -- ({xb},{y});")
            # crochets : fermé = vers l'intérieur, ouvert = vers l'extérieur (convention française)
            if a is not None:
                ouvert = crochets[0] == "]"
                d = -1 if ouvert else 1
                T.append(rf"\draw[otGreenDark,line width=1.1pt] ({xa + 0.09 * d},{y + 0.16}) -- ({xa},{y + 0.16}) -- ({xa},{y - 0.14}) -- ({xa + 0.09 * d},{y - 0.14});")
            if b is not None:
                c = crochets[-1]
                ouvert = c == "["
                d = 1 if ouvert else -1
                T.append(rf"\draw[otGreenDark,line width=1.1pt] ({xb + 0.09 * d},{y + 0.16}) -- ({xb},{y + 0.16}) -- ({xb},{y - 0.14}) -- ({xb + 0.09 * d},{y - 0.14});")
    T.append(r"\end{tikzpicture}")
    return "\n".join(T)


FIGURES["a3_corrige"] = droites()


# --------------------------------------------------------------- organigrammes
def fl(a, b, vert, txt=None, pos="above", trajet="--"):
    st = "flecheV" if vert else "fleche"
    lab = ""
    if txt:
        lab = rf" node[{'ouinonV' if vert else 'ouinon'},midway,{pos}=1.3mm] {{{txt}}}"
    return rf"\draw[{st}] {a} {trajet}{lab} {b};"


# b4 : quadrants, x = 7, y = -2 : x > 0 oui, puis y > 0 non -> q = 4
x, y = 7, -2
POINTS["b4"] = (x, y)
FIGURES["b4_corrige"] = "\n".join([
    r"\begin{tikzpicture}[x=10mm,y=10mm]",
    r"\node[test] (t1) at (0,0) {x > 0 ?};",
    r"\node[test] (t2) at (-2.4,-1.5) {y > 0 ?};",
    r"\node[test] (t3) at (2.4,-1.5) {y > 0 ?};",
    r"\node[blocN] (q1) at (-3.5,-3.1) {q = 1};",
    r"\node[bloc] (q4) at (-1.3,-3.1) {q = 4};",
    r"\node[blocN] (q2) at (1.3,-3.1) {q = 2};",
    r"\node[blocN] (q3) at (3.5,-3.1) {q = 3};",
    fl("(t1.south west)", "(t2.north)", True, "oui", "above left"),
    fl("(t1.south east)", "(t3.north)", False, "non", "above right"),
    fl("(t2.south west)", "(q1.north)", False, "oui", "left"),
    fl("(t2.south east)", "(q4.north)", True, "non", "right"),
    fl("(t3.south west)", "(q2.north)", False, "oui", "left"),
    fl("(t3.south east)", "(q3.north)", False, "non", "right"),
    r"\node[legendeV,anchor=north] at (-1.3,-3.6) {x = 7, y = -2 : q vaut 4};",
    r"\end{tikzpicture}",
])

# --------------------------------------------------------------- c3 : 7 -> 22 -> 11 -> 34
def f(n):
    if n % 2 == 0:
        return n // 2
    return 3 * n + 1


chaine = [7]
for _ in range(3):
    chaine.append(f(chaine[-1]))
POINTS["c3"] = chaine
T = [r"\begin{tikzpicture}[x=10mm,y=10mm]"]
for i, v in enumerate(chaine):
    T.append(rf"\node[{'bloc' if i == len(chaine) - 1 else 'blocN'}] (n{i}) at ({i * 2.15},0) {{{v}}};")
for i in range(len(chaine) - 1):
    regle = "3n + 1" if chaine[i] % 2 else "n // 2"
    T.append(rf"\draw[flecheV] (n{i}.east) -- (n{i + 1}.west) node[ouinonV,midway,above=1.3mm] {{{regle}}};")
    T.append(rf"\node[ouinon,anchor=north] at ({i * 2.15 + 1.075},-0.25) {{{'impair' if chaine[i] % 2 else 'pair'}}};")
T.append(r"\end{tikzpicture}")
FIGURES["c3_corrige"] = "\n".join(T)


# --------------------------------------------------------------- c4 : tarifs selon l'âge, frontières
def prix_c4(age):
    if age < 6:
        return 0
    elif age < 14:
        return 7
    elif age < 60:
        return 11
    else:
        return 8


POINTS["c4"] = {a: prix_c4(a) for a in (5, 6, 14, 60)}
# bandes de tarif (cases de même largeur : schéma des cas, pas une échelle des âges)
bandes = [("0 à 5 ans", 0), ("6 à 13 ans", 7), ("14 à 59 ans", 11), ("60 ans et +", 8)]
w = 2.3
T = [r"\begin{tikzpicture}[x=10mm,y=10mm]"]
for k, (txt, p) in enumerate(bandes):
    assert prix_c4({0: 3, 1: 10, 2: 30, 3: 70}[k]) == p
    T.append(rf"\node[bande,text width={w * 10 - 2.4}mm,font=\otRegular\fontsize{{8.5}}{{10.5}}\selectfont] at ({k * w + w / 2},0) {{{txt}\\\textbf{{{p} €}}}};")
for k, v in enumerate((6, 14, 60), start=1):
    T.append(rf"\draw[otGreenDark,line width=1.1pt] ({k * w},-0.68) -- ({k * w},-0.9);")
    T.append(rf"\node[legendeV,anchor=north] at ({k * w},-0.92) {{{v}}};")
T.append(rf"\node[legendeV,anchor=north west] at (0,-1.45) {{valeurs frontières à tester : 6, 14 et 60}};")
T.append(r"\end{tikzpicture}")
FIGURES["c4_corrige"] = "\n".join(T)


# --------------------------------------------------------------- épreuve : prix du parking
def prix(minutes, abonne):
    if abonne:
        return 0
    if minutes <= 30:
        return 0
    heures = (minutes + 59) // 60
    p = 2 * heures
    if p > 15:
        p = 15
    return p


POINTS["ex"] = {m: prix(m, False) for m in range(0, 601)}

FIGURES["x6_corrige"] = "\n".join([
    r"\begin{tikzpicture}[x=10mm,y=10mm]",
    r"\node[test] (t1) at (0,0) {abonne ?};",
    r"\node[blocGris] (r1) at (4.4,0) {return 0};",
    r"\node[test] (t2) at (0,-1.35) {minutes <= 30 ?};",
    r"\node[blocGris] (r2) at (4.4,-1.35) {return 0};",
    r"\node[bloc,align=left] (c) at (0,-2.85) {heures = 559 // 60 = 9\\p = 2 * 9 = 18};",
    r"\node[test] (t3) at (0,-4.35) {p > 15 ?};",
    r"\node[bloc] (s) at (4.4,-4.35) {p = 15};",
    r"\node[bloc] (r) at (0,-5.8) {return p : 15};",
    fl("(t1.east)", "(r1.west)", False, "oui", "above"),
    fl("(t1.south)", "(t2.north)", True, "non", "right"),
    fl("(t2.east)", "(r2.west)", False, "oui", "above"),
    fl("(t2.south)", "(c.north)", True, "non", "right"),
    fl("(c.south)", "(t3.north)", True),
    fl("(t3.east)", "(s.west)", True, "oui", "above"),
    fl("(t3.south)", "(r.north)", False, "non", "left"),
    r"\draw[flecheV] (s.south) |- (r.east);",
    r"\node[legendeV,anchor=north west] at (-2.3,-6.35) {appel prix(500, False) : chemin en vert};",
    r"\end{tikzpicture}",
])

# x8 : prix en fonction de la durée (non abonné) ; marches (a ; b] fermées à droite
marches = []
m = 31
while m <= 600:
    v = prix(m, False)
    fin = m
    while fin + 1 <= 600 and prix(fin + 1, False) == v:
        fin += 1
    marches.append((m - 1, fin, v))
    m = fin + 1
POINTS["x8_marches"] = marches
seuil = next(k for k in range(601) if prix(k, False) == 15)
POINTS["x8"] = seuil
L = []
for a, b, v in marches:
    st = "otGreenDark" if v == 15 else "otNavy"
    L.append(rf"\draw[{st},line width=1.3pt] (axis cs:{a},{v}) -- (axis cs:{b},{v});")
    L.append(rf"\draw[{st},fill=white,line width=0.8pt] (axis cs:{a},{v}) circle (1.6pt);")
    if b < 600:
        L.append(rf"\fill[{st}] (axis cs:{b},{v}) circle (1.6pt);")
FIGURES["x8_corrige"] = r"""
\begin{tikzpicture}
\begin{axis}[otSuite, xmajorgrids=false, width=7cm, height=4.6cm, xmin=0, xmax=640, ymin=0, ymax=18.5,
  xtick={0,120,240,360,480,600}, ytick={0,4,8,12,15}, xlabel={min}, ylabel={prix (€)}]
  \draw[otNavy,line width=1.3pt] (axis cs:0,0) -- (axis cs:30,0);
  \fill[otNavy] (axis cs:30,0) circle (1.6pt);
  """ + "\n  ".join(L) + r"""
  \node[legendeV,anchor=south east] at (axis cs:""" + f"{seuil - 8}" + r""",15.6) {plafond 15 € dès """ + f"{seuil}" + r""" min};
\end{axis}
\end{tikzpicture}"""
