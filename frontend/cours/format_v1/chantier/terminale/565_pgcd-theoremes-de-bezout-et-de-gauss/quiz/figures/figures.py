# -*- coding: utf-8 -*-
"""Figures du quiz « PGCD, théorèmes de Bézout et de Gauss » (maths expertes, notion 565).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Valeurs calculées ici (POINTS, recoupées par verif_quiz.py) ; réponses en vert ; aucun texte sur un trait.
"""
FIGURES = {}
POINTS = {}

PREAMBULE_EXTRA = r"""
\colorlet{otGreenTint}{otGreen!18}
\pgfplotsset{otSuite/.style={
  axis lines=left,
  axis line style={otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}},
  tick style={otMuted,line width=0.5pt}, major tick length=3pt, tick align=outside,
  ticklabel style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
  grid=major, grid style={otRule!75,line width=0.35pt},
  every axis x label/.style={at={(current axis.south east)},anchor=west,font=\normalsize,text=otMuted,xshift=3pt},
  every axis y label/.style={at={(current axis.north west)},anchor=south,font=\normalsize,text=otMuted,yshift=4pt},
  scale only axis, clip=false, axis on top=false,
}}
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


# --------------------------------------------------------------- a3 : algorithme d'Euclide pour 437 et 323
def euclide(a, b):
    etapes = []
    while b:
        q, r = divmod(a, b)
        etapes.append((a, b, q, r))
        a, b = b, r
    return etapes, a


etapes, d = euclide(437, 323)
POINTS["a3"] = (etapes, d)
larg = [4.6, 1.6]
T = [r"\begin{tikzpicture}[x=10mm,y=10mm]"]
for k, t in enumerate(["division euclidienne", "reste"]):
    x0 = sum(larg[:k])
    T.append(rf"\draw[caseO] ({x0},0) rectangle ({x0 + larg[k]},0.66);")
    T.append(rf"\node[entete] at ({x0 + larg[k] / 2},0.33) {{{t}}};")
y = 0
for i, (a, b, q, r) in enumerate(etapes):
    y -= 0.62
    vert = (r == d) or (i == len(etapes) - 1 and False)
    st, tx = ("caseV", "nombreV") if r == d else ("caseB", "nombre")
    T.append(rf"\draw[caseB] (0,{y}) rectangle ({larg[0]},{y + 0.62});")
    T.append(rf"\node[nombre] at ({larg[0] / 2},{y + 0.31}) {{${a} = {b} \times {q} + {r}$}};")
    T.append(rf"\draw[{st}] ({larg[0]},{y}) rectangle ({sum(larg)},{y + 0.62});")
    T.append(rf"\node[{tx}] at ({larg[0] + larg[1] / 2},{y + 0.31}) {{${r}$}};")
T.append(rf"\node[legendeV,anchor=north west] at (0,{y - 0.12}) {{dernier reste non nul : $\mathrm{{PGCD}}(437, 323) = {d}$}};")
T.append(r"\end{tikzpicture}")
FIGURES["a3_corrige"] = "\n".join(T)

# --------------------------------------------------------------- c3 : points entiers de 4x − 5y = 3 avec 0 ≤ x ≤ 30
pts = [(x, (4 * x - 3) // 5) for x in range(0, 31) if (4 * x - 3) % 5 == 0 and (4 * x - 3) // 5 >= 0]
POINTS["c3"] = pts
marques = "\n  ".join(rf"\fill[otGreenDark] (axis cs:{x},{y}) circle (2.4pt);" for x, y in pts)
FIGURES["c3_corrige"] = r"""
\begin{tikzpicture}
\begin{axis}[otSuite, xmajorgrids=false, width=7cm, height=5.2cm, xmin=0, xmax=32, ymin=0, ymax=25,
  xtick={0,5,...,30}, ytick={0,5,...,20}, xlabel={$x$}, ylabel={$y$}]
  \addplot[otNavy!70, line width=0.9pt, domain=0.75:31] {(4*x-3)/5};
  """ + marques + r"""
  \node[legendeV,anchor=north west] at (axis cs:14.5,7.6) {$6$ points : $(2\,;1)$, $(7\,;5)$, …, $(27\,;21)$};
\end{axis}
\end{tikzpicture}"""

# --------------------------------------------------------------- épreuve : N ≡ 17 (mod 35), solutions jusqu'à 200, fenêtre [100 ; 150]
sol = [n for n in range(0, 201) if n % 5 == 2 and n % 7 == 3]
POINTS["ex"] = sol
sx = 0.042
T = [r"\begin{tikzpicture}[x=10mm,y=10mm]",
     rf"\fill[otGreen!14] ({100 * sx},-0.22) rectangle ({150 * sx},0.22);",
     rf"\draw[axeN] (0,0) -- ({210 * sx},0);"]
for v in range(0, 201, 50):
    T.append(rf"\draw[otMuted,line width=0.5pt] ({v * sx},-0.08) -- ({v * sx},0.08);")
    T.append(rf"\node[legende,anchor=north] at ({v * sx},-0.26) {{${v}$}};")
for n in sol:
    st = "otGreenDark" if 100 <= n <= 150 else "otNavy"
    T.append(rf"\fill[{st}] ({n * sx},0) circle (2.3pt);")
    T.append(rf"\node[{'legendeV' if st == 'otGreenDark' else 'legende'},anchor=south] at ({n * sx},0.3) {{${n}$}};")
T.append(rf"\node[legendeV,anchor=north west] at (0,-0.75) {{$N = 17 + 35m$ ; entre $100$ et $150$ : $N = 122$}};")
T.append(r"\end{tikzpicture}")
FIGURES["x5_corrige"] = "\n".join(T)
