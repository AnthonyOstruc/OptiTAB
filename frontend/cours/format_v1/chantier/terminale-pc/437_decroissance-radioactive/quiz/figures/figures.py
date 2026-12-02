# -*- coding: utf-8 -*-
"""Figures du quiz « Décroissance radioactive » (physique-chimie Terminale, notion 437).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils du cours (../../figures/figures.py). Courbes calculées à partir de POINTS (recoupées par verif_quiz.py) ;
graduations choisies pour qu'aucune lecture ne tombe sur une ligne du quadrillage ; réponses en vert.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig437_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}
tikz, axe, courbe, serie, segment, point, texte, coords = (_c.tikz, _c.axe, _c.courbe, _c.serie, _c.segment, _c.point,
                                                          _c.texte, _c.coords)
GUIDE_V, GUIDE_G = _c.GUIDE_V, _c.GUIDE_G


def decroissance(a0, t12):
    return lambda t: a0 * 2 ** (-t / t12)


# --------------------------------------------------------------- a1 : extrait du diagramme (N,Z), noyau X = strontium 94
POINTS["a1"] = (56, 38)
_bas = [(_c.n_stable(z) - 4, z) for z in range(20, 51)]
_haut = [(_c.n_stable(z) + 4, z) for z in range(50, 19, -1)]
OPT_NZ = (r"width=6.4cm, height=5.0cm, xmin=30, xmax=70, ymin=20, ymax=50, xtick={30,40,...,70}, ytick={20,30,40,50}, "
          r"minor tick num=1, clip=true, xlabel={$N$}, ylabel={$Z$}")
_base_nz = (r"\addplot[draw=none, fill=otNavy!30] coordinates {" + coords(_bas + _haut) + "} -- cycle;\n"
            + texte(33, 46, r"vallée de stabilité", "legN,fill=white")
            + r"\fill[otInk] (axis cs:56,38) circle (2.2pt);" "\n"
            + texte(56.8, 36.6, r"X", "leg,fill=white"))
FIGURES["a1_enonce"] = tikz(axe(OPT_NZ, _base_nz))
FIGURES["a1_corrige"] = tikz(axe(OPT_NZ, _base_nz
    + r"\draw[otGreenDark,line width=1pt,-{Stealth[length=2.2mm]}] (axis cs:56,38) -- (axis cs:52.6,41.4);" "\n"
    + texte(43, 26, r"$\beta^-$ : $N - 1$, $Z + 1$\\le noyau se rapproche\\de la vallée", "legV,fill=white")))

# --------------------------------------------------------------- b1 : sodium 24, t1/2 = 15 h, A0 = 800 kBq
B1 = dict(a0=800.0, t12=15.0)
POINTS["b1"] = B1
fb1 = decroissance(B1["a0"], B1["t12"])
OPT_B1 = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=62, ymin=0, ymax=880, xtick={0,20,40,60}, ytick={0,250,500,750}, "
          r"xlabel={$t$ (h)}, ylabel={$A$ (kBq)}")
_cb1 = courbe(serie(fb1, 0, 60))
for k in (1, 2, 3):
    t, a = 15 * k, fb1(15 * k)
    _cb1 += segment(t, 0, t, a, GUIDE_V) + point(t, a)
_cb1 += (texte(16.5, 430, r"$400$", "legV,fill=white") + texte(31.5, 230, r"$200$", "legV,fill=white")
         + texte(47, 175, r"$100 = 800/8$", "legV,fill=white"))
FIGURES["b1_corrige"] = tikz(axe(OPT_B1, _cb1))

# --------------------------------------------------------------- b3 : gallium 68, t1/2 = 68 min, A0 = 140 MBq
B3 = dict(a0=140.0, t12=68.0)
POINTS["b3"] = B3
fb3 = decroissance(B3["a0"], B3["t12"])
OPT_B3 = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=212, ymin=0, ymax=152, xtick={0,40,...,200}, ytick={0,20,...,140}, "
          r"minor x tick num=1, xlabel={$t$ (min)}, ylabel={$A$ (MBq)}")
_cb3 = courbe(serie(fb3, 0, 205))
FIGURES["b3_enonce"] = tikz(axe(OPT_B3, _cb3))
FIGURES["b3_corrige"] = tikz(axe(OPT_B3, _cb3
    + segment(0, 70, 68, 70, GUIDE_V) + segment(68, 70, 68, 0, GUIDE_V) + point(68, 70)
    + texte(75, 103, r"$\dfrac{A_0}{2} = 70$ MBq", "legV,fill=white")
    + texte(71, 10, r"$t_{1/2} = 68$ min", "legV,fill=white")))

# --------------------------------------------------------------- c2 : pouvoir de pénétration (cours) et contamination
FIGURES["c2_corrige"] = _c.FIGURES["c_penetration"].replace(
    r"\end{tikzpicture}",
    r"\node[legV,anchor=north west,align=left] at (-0.9,-2.0) {ingéré, un émetteur $\alpha$ irradie directement"
    r"\\les cellules voisines : il est très dangereux};" "\n" r"\end{tikzpicture}")

# --------------------------------------------------------------- c3 : carbone 14, A0 = 0,23 Bq/g, A = 0,16 Bq/g
C3 = dict(a0=0.23, a=0.16, t12=5700.0)
C3["t"] = C3["t12"] / math.log(2) * math.log(C3["a0"] / C3["a"])
POINTS["c3"] = C3
fc3 = decroissance(C3["a0"], C3["t12"])
OPT_C3 = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=21000, ymin=0, ymax=0.26, xtick={0,5000,10000,15000,20000}, "
          r"ytick={0,0.05,...,0.25}, xlabel={$t$ (ans)}, ylabel={$A$ (Bq par g de C)}, "
          r"scaled x ticks=false, xticklabel style={/pgf/number format/1000 sep={\,}}, "
          r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=2,/pgf/number format/fixed zerofill}")
FIGURES["c3_corrige"] = tikz(axe(OPT_C3, courbe(serie(fc3, 0, 20000))
    + segment(0, C3["a"], C3["t"], C3["a"], GUIDE_V) + segment(C3["t"], C3["a"], C3["t"], 0, GUIDE_V)
    + point(C3["t"], C3["a"])
    + texte(4300, 0.175, r"$A = 0{,}16$ à $t \approx 3\,000$ ans", "legV,fill=white")))


# --------------------------------------------------------------- c4, x6 : la dose diminue comme le carré de la distance
def distance(d1, k, lab1, lab2, note):
    r1, r2 = 0.55, 0.55 * k
    return rf"""\begin{{tikzpicture}}[x=1cm,y=1cm]
\filldraw[draw=otInk!70,fill=otOrange!30,line width=0.6pt] (0,0) circle (0.12);
\draw[otNavy,line width=0.8pt] (0,0) circle ({r1});
\draw[otGreenDark,line width=0.8pt] (0,0) circle ({r2});
\draw[otNavy,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({r1 * 0.707:.3f},{-r1 * 0.707:.3f});
\draw[otGreenDark,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({r2:.3f},0);
\node[legN,anchor=north east] at ({-r1 * 0.75:.3f},{-r1 * 0.75:.3f}) {{{lab1}}};
\node[legV,anchor=south] at ({r2 / 2 + 0.25:.3f},0.08) {{{lab2}}};
\node[legV,anchor=west,align=left] at ({r2 + 0.3:.3f},0.3) {{{note}}};
\end{{tikzpicture}}"""


FIGURES["c4_corrige"] = distance(1, 3, r"$d$", r"$3\,d$", r"aire $\times\,9$\\dose $\div\,9$")
FIGURES["x6_corrige"] = distance(0.5, 4, r"$0{,}50$ m", r"$2{,}0$ m", r"distance $\times\,4$\\dose $\div\,16$")

# --------------------------------------------------------------- épreuve : technétium 99m, t1/2 = 6,0 h, A0 = 600 MBq
EX = dict(a0=600.0, t12=6.0, dt=11.0)
EX["a"] = EX["a0"] * 2 ** (-EX["dt"] / EX["t12"])
POINTS["ex"] = EX
fex = decroissance(EX["a0"], EX["t12"])
OPT_EX = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=31, ymin=0, ymax=660, xtick={0,5,...,30}, ytick={0,100,...,600}, "
          r"xlabel={$t$ (h)}, ylabel={$A$ (MBq)}")
_cex = courbe(serie(fex, 0, 30))
FIGURES["ex_enonce"] = tikz(axe(OPT_EX, _cex))
FIGURES["x3_corrige"] = tikz(axe(OPT_EX, _cex
    + segment(EX["dt"], 0, EX["dt"], EX["a"], GUIDE_V) + segment(0, EX["a"], EX["dt"], EX["a"], GUIDE_V)
    + point(EX["dt"], EX["a"])
    + texte(12, 260, r"$A \approx 168$ MBq", "legV,fill=white")
    + texte(11.6, 40, r"$t = 11$ h", "legV,fill=white")))
