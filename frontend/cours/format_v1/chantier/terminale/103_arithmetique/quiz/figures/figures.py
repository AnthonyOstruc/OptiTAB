# -*- coding: utf-8 -*-
"""Figures du quiz « Divisibilité, division euclidienne et congruences » (maths expertes, notion 103).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Tables de restes calculées ici (POINTS), recoupées par verif_quiz.py ; réponses en vert ; aucun texte sur un trait.
"""
FIGURES = {}
POINTS = {}

PREAMBULE_EXTRA = r"""
\colorlet{otGreenTint}{otGreen!18}
\tikzset{
  caseB/.style={draw=otMuted,fill=white,line width=0.6pt},
  caseO/.style={draw=otMuted,fill=otRule!45,line width=0.6pt},
  caseV/.style={draw=otGreenDark,fill=otGreenTint,line width=0.9pt},
  nombre/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt},
  nombreV/.style={font=\otMedium\fontsize{9.5}{11}\selectfont,text=otGreenDark,inner sep=1pt},
  entete/.style={font=\otMedium\fontsize{9}{11}\selectfont,text=otNavy,inner sep=1pt},
  legendeV/.style={font=\otMedium\fontsize{9}{10}\selectfont,text=otGreenDark,inner sep=1.5pt},
  legende/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1.5pt},
  axeN/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
}
"""


def table(titres, lignes, verts, larg_titre=2.7, larg=0.95, legendes=()):
    """Table à deux lignes (ou plus) : titres à gauche ; colonnes de valeurs ; colonnes « vertes » mises en évidence."""
    T = [r"\begin{tikzpicture}[x=10mm,y=10mm]"]
    h = 0.62
    for r, (titre, vals) in enumerate(zip(titres, lignes)):
        y = -r * h
        T.append(rf"\draw[caseO] (0,{y}) rectangle ({larg_titre},{y + h});")
        T.append(rf"\node[entete] at ({larg_titre / 2},{y + h / 2}) {{{titre}}};")
        for j, v in enumerate(vals):
            x0 = larg_titre + j * larg
            st, tx = ("caseV", "nombreV") if j in verts else ("caseB", "nombre")
            T.append(rf"\draw[{st}] ({x0},{y}) rectangle ({x0 + larg},{y + h});")
            T.append(rf"\node[{tx}] at ({x0 + larg / 2},{y + h / 2}) {{{v}}};")
    y = -(len(lignes) - 1) * h
    for k, (texte, style) in enumerate(legendes):
        T.append(rf"\node[{style},anchor=north west] at (0,{y - 0.14 - 0.45 * k}) {{{texte}}};")
    T.append(r"\end{tikzpicture}")
    return "\n".join(T)


# --------------------------------------------------------------- a1 : −23 = 5 × (−5) + 2 sur la droite des entiers
a, b = -23, 5
q, r = a // b, a % b
POINTS["a1"] = (q, r)
sx = 0.62
X = lambda v: (v + 27) * sx  # noqa: E731
T = [r"\begin{tikzpicture}[x=10mm,y=10mm]", rf"\draw[axeN] ({X(-27)},0) -- ({X(-17.2)},0);"]
for v in range(-27, -17):
    multiple = v % 5 == 0
    T.append(rf"\draw[otMuted,line width={'0.9' if multiple else '0.5'}pt] ({X(v)},-0.08) -- ({X(v)},0.08);")
    if v in (-25, -23, -20):
        T.append(rf"\node[{'legendeV' if v == a else 'legende'},anchor=north] at ({X(v)},-0.12) {{${v}$}};")
T.append(rf"\fill[otNavy] ({X(5 * q)},0) circle (2.2pt);")
T.append(rf"\fill[otGreenDark] ({X(a)},0) circle (2.4pt);")
T.append(rf"\draw[otGreenDark,line width=1pt,-{{Stealth[length=2mm]}}] ({X(5 * q)},0.22) to[bend left=35] ({X(a)},0.22);")
T.append(rf"\node[legendeV,anchor=south] at ({(X(5 * q) + X(a)) / 2},0.5) {{$r = {r}$}};")
T.append(rf"\node[legendeV,anchor=north west] at (0,-0.65) {{$-23 = 5 \times (-5) + 2$, avec $0 \leqslant 2 < 5$}};")
T.append(r"\end{tikzpicture}")
FIGURES["a1_corrige"] = "\n".join(t for t in T if t)

# --------------------------------------------------------------- b3 : restes de 2^k modulo 9
restes = [pow(2, k, 9) for k in range(1, 7)]
POINTS["b3"] = restes
FIGURES["b3_corrige"] = table(
    [r"$k$", r"reste de $2^k$ mod $9$"], [[str(k) for k in range(1, 7)], [str(v) for v in restes]], verts={4, 5},
    larg_titre=3.3, larg=0.85,
    legendes=[(r"$2^6 \equiv 1$ : période $6$ ; $2027 = 6 \times 337 + 5$, donc $2^{2027} \equiv 2^5 \equiv 5$", "legendeV")])

# --------------------------------------------------------------- c3 : carrés modulo 7
carres = [x * x % 7 for x in range(7)]
POINTS["c3"] = carres
FIGURES["c3_corrige"] = table(
    [r"reste de $x$", r"reste de $x^2$"], [[str(x) for x in range(7)], [str(v) for v in carres]], verts=set(),
    larg_titre=2.5, larg=0.78,
    legendes=[(r"un carré est congru à $0$, $1$, $2$ ou $4$ modulo $7$", "legendeV")])
