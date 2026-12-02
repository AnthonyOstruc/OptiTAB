# -*- coding: utf-8 -*-
"""Figures du quiz « Cinétique chimique » (physique-chimie Terminale, notion 435).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils et styles du cours (../../figures/figures.py) ; toutes les courbes sont CALCULÉES (loi d'ordre 1) à partir
des données de POINTS, recoupées par verif_quiz.py ; réponses en vert ; énoncés sans réponse ; aucun texte sur un trait.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig435_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}
tikz, axe, courbe, serie, segment, point, texte, points = (_c.tikz, _c.axe, _c.courbe, _c.serie, _c.segment, _c.point,
                                                         _c.texte, _c.points)
LN2 = math.log(2)

# --------------------------------------------------------------- a4 : produit, [P]f = 12,0 mmol/L, k = 0,050 min-1
# Tangente à l'origine : pente k [P]f = 0,60 mmol/L/min ; elle atteint le palier 12,0 à t = 1/k = 20 min.
A4 = dict(cf=12.0, k=0.050)
POINTS["a4"] = A4
fa4 = lambda t: A4["cf"] * (1 - math.exp(-A4["k"] * t))  # noqa: E731
OPT_A4 = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=61, ymin=0, ymax=14, xtick={0,10,...,60}, ytick={0,2,...,12}, "
          r"minor x tick num=1, minor y tick num=1, " + _c.XT_MIN + ", " + _c.YP)
_base_a4 = courbe(serie(fa4, 0, 60))
FIGURES["a4_enonce"] = tikz(axe(OPT_A4, _base_a4
    + segment(0, 0, 20, 12, _c.TANG)
    + texte(21, 12.9, r"tangente à $t = 0$", "legG,fill=white")))
FIGURES["a4_corrige"] = tikz(axe(OPT_A4, _base_a4
    + segment(0, 0, 20, 12, _c.TANG_V)
    + point(0, 0) + point(20, 12)
    + segment(20, 0, 20, 12, _c.GUIDE_V)
    + texte(21, 12.9, r"pente $= \dfrac{12{,}0 - 0}{20 - 0}$", "legV,fill=white")
    + texte(30, 4.0, r"$v_\mathrm{app}(0) = 0{,}60$\\mmol$\cdot$L$^{-1}\cdot$min$^{-1}$", "legV,fill=white")))

# --------------------------------------------------------------- b3 : produit, [P]f = 9,0 mmol/L, t1/2 = 7,5 min
B3 = dict(cf=9.0, t12=7.5)
B3["k"] = LN2 / B3["t12"]
POINTS["b3"] = B3
fb3 = lambda t: B3["cf"] * (1 - math.exp(-B3["k"] * t))  # noqa: E731
OPT_B3 = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=41, ymin=0, ymax=11, xtick={0,5,...,40}, ytick={0,2,...,10}, "
          r"minor x tick num=4, minor y tick num=1, " + _c.XT_MIN + ", " + _c.YP)
_base_b3 = courbe(serie(fb3, 0, 40))
FIGURES["b3_enonce"] = tikz(axe(OPT_B3, _base_b3))
FIGURES["b3_corrige"] = tikz(axe(OPT_B3, _base_b3
    + segment(0, 9, 40, 9, _c.GUIDE_G)
    + segment(0, 4.5, B3["t12"], 4.5, _c.GUIDE_V) + segment(B3["t12"], 4.5, B3["t12"], 0, _c.GUIDE_V)
    + point(B3["t12"], 4.5)
    # étiquettes sur une ligne, centrées entre deux lignes principales du quadrillage ; le palier est noté
    # au-dessus du cadre (hors du quadrillage)
    + r"\node[legG,anchor=south east] at (rel axis cs:1,1) {palier : $[\mathrm{P}]_\mathrm{f} = 9{,}0$};" + "\n"
    + texte(8.6, 3.0, r"$[\mathrm{P}]_\mathrm{f}/2 = 4{,}5$", "legV,fill=white")
    + texte(8.6, 1.0, r"$t_{1/2} = 7{,}5$ min", "legV,fill=white")))

# --------------------------------------------------------------- c3 : ln([R]/[R]0) = -k t, k = 0,040 min-1
C3 = dict(k=0.040, t=[0, 5, 10, 15, 20, 25, 30])
C3["y"] = [round(-C3["k"] * t, 3) for t in C3["t"]]
POINTS["c3"] = C3
OPT_C3 = (r"width=6.6cm, height=5.0cm, axis x line=bottom, axis y line=left, x label style={at={(rel axis cs:1,0)},anchor=west}, xmin=0, xmax=33, ymin=-1.4, ymax=0.1, xtick={0,5,...,30}, "
          r"ytick={-1.2,-1,...,0}, minor x tick num=4, minor y tick num=1, " + _c.XT_MIN
          + r", ylabel={$\ln\left(\dfrac{[\mathrm{R}]}{[\mathrm{R}]_0}\right)$}, "
          + r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}")
_pts_c3 = list(zip(C3["t"], C3["y"]))
FIGURES["c3_enonce"] = tikz(axe(OPT_C3, points(_pts_c3)))
FIGURES["c3_corrige"] = tikz(axe(OPT_C3,
    segment(0, 0, 32, -C3["k"] * 32, _c.TANG_V) + points(_pts_c3)
    + segment(25, -1.0, 25, -1.4, _c.GUIDE_V) + segment(0, -1.0, 25, -1.0, _c.GUIDE_V)
    + point(25, -1.0)
    + texte(1, -1.12, r"$-1{,}00$ à $t = 25$ min", "legV,fill=white")
    + texte(12.5, -0.12, r"pente $= -\dfrac{1{,}00}{25} = -0{,}040$", "legV,fill=white")))

# --------------------------------------------------------------- épreuve : bleu patenté E131 + eau de Javel, A0 = 0,900, k = 0,12 min-1
EX = dict(kBL=0.100, c0=9.0, k=0.12)           # A = kBL c (c en µmol/L) ; ordre 1 (ions hypochlorite en large excès)
EX["A0"] = EX["kBL"] * EX["c0"]
EX["t12"] = LN2 / EX["k"]
POINTS["ex"] = EX
fex = lambda t: EX["A0"] * math.exp(-EX["k"] * t)  # noqa: E731
OPT_EX = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=31, ymin=0, ymax=1.0, xtick={0,5,...,30}, ytick={0,0.2,...,0.8}, "
          r"minor x tick num=4, minor y tick num=1, " + _c.XT_MIN + r", ylabel={$A$}, "
          + r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1}")
_base_ex = courbe(serie(fex, 0, 30))
FIGURES["ex_enonce"] = tikz(axe(OPT_EX, _base_ex))
FIGURES["x4_corrige"] = tikz(axe(OPT_EX, _base_ex
    + segment(0, EX["A0"] / 2, EX["t12"], EX["A0"] / 2, _c.GUIDE_V)
    + segment(EX["t12"], EX["A0"] / 2, EX["t12"], 0, _c.GUIDE_V)
    + point(EX["t12"], EX["A0"] / 2)
    + texte(9, 0.62, r"$\dfrac{A_0}{2} = 0{,}450$", "legV,fill=white")
    + texte(EX["t12"] + 0.5, 0.06, r"$t_{1/2} \approx 5{,}8$ min", "legV,fill=white")))

# x3 : lecture à t = 8,5 min (entre deux lignes du quadrillage) : A = 0,325 -> 3,25 µmol/L
EX["t3"] = 8.5
EX["A3"] = round(fex(EX["t3"]), 3)
FIGURES["x3_corrige"] = tikz(axe(OPT_EX, _base_ex
    + segment(EX["t3"], 0, EX["t3"], EX["A3"], _c.GUIDE_V) + segment(0, EX["A3"], EX["t3"], EX["A3"], _c.GUIDE_V)
    + point(EX["t3"], EX["A3"])
    + texte(0.4, 0.27, r"$A = 0{,}325$", "legV,fill=white")
    + texte(EX["t3"] + 0.5, 0.06, r"$t = 8{,}5$ min", "legV,fill=white")))

# x6 : ln(A/A0) = -k t, mesures toutes les 2 min (tableau de l'énoncé)
EX["t6"] = [0, 2, 4, 6, 8]
EX["ln6"] = [round(-EX["k"] * t, 2) for t in EX["t6"]]
OPT_X6 = (r"width=6.6cm, height=5.0cm, axis x line=bottom, axis y line=left, x label style={at={(rel axis cs:1,0)},anchor=west}, "
          r"xmin=0, xmax=9.6, ymin=-1.1, ymax=0.08, xtick={0,2,...,8}, ytick={-1,-0.8,...,0}, minor x tick num=1, "
          + _c.XT_MIN + r", ylabel={$\ln\left(\dfrac{A}{A_0}\right)$}, "
          + r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}")
FIGURES["x6_corrige"] = tikz(axe(OPT_X6,
    segment(0, 0, 9.2, -EX["k"] * 9.2, _c.TANG_V) + points(list(zip(EX["t6"], EX["ln6"])))
    + texte(2.0, -0.1, r"pente $= -0{,}96/8 = -0{,}12$ min$^{-1}$", "legV,fill=white")))

# x8 : 25 °C (t1/2 = 5,8 min) et 35 °C (t1/2 = 2,5 min) : même état final A = 0
EX["t12_35"] = 2.5
f35 = lambda t: EX["A0"] * math.exp(-LN2 / EX["t12_35"] * t)  # noqa: E731
FIGURES["x8_corrige"] = tikz(axe(OPT_EX, _base_ex
    + courbe(serie(f35, 0, 30), r"otGreenDark,line width=1.3pt")
    + segment(0, EX["A0"] / 2, EX["t12"], EX["A0"] / 2, _c.GUIDE_G)
    + point(EX["t12_35"], EX["A0"] / 2) + point(EX["t12"], EX["A0"] / 2, "otNavy")
    # légende au-dessus du cadre : les courbes se croisent partout ailleurs
    + r"\node[legN,anchor=south west] at (rel axis cs:0.30,1) {bleu : $25\ ^\circ$C};" + "\n"
    + r"\node[legV,anchor=south west] at (rel axis cs:0.66,1) {vert : $35\ ^\circ$C};" + "\n"))

# --------------------------------------------------------------- a2, a3 : suivi par la pression (flacon fermé)
def montage_pression(corrige=False):
    s = r"""\begin{tikzpicture}[line join=round,line cap=round]
\fill[otNavy!12] (0,0) -- (0.472,0.75) -- (1.728,0.75) -- (2.2,0) -- cycle;
\draw[otInk,line width=0.9pt] (0.85,2.0) -- (0.85,1.35) -- (0,0) -- (2.2,0) -- (1.35,1.35) -- (1.35,2.0);
\fill[otInk!70] (0.78,1.9) rectangle (1.42,2.25);
\foreach \x/\y in {0.6/0.25,1.0/0.45,1.45/0.2,1.25/0.58,0.85/0.14,1.7/0.4}{\draw[otNavy!60,line width=0.4pt,fill=white] (\x,\y) circle (0.07);}
\draw[otMuted,line width=0.9pt] (1.1,2.25) -- (1.1,2.65) -- (3.7,2.65) -- (3.7,2.05);
\draw[otNavy,line width=0.8pt,fill=white,rounded corners=2pt] (2.45,1.35) rectangle (4.95,2.05);
\node[et] at (3.7,1.7) {$\Delta p = +\,8{,}0$ kPa};
\node[legG,anchor=north] at (3.7,1.25) {capteur de pression};
\node[legG,anchor=north] at (1.1,-0.1) {flacon fermé};
\node[legG,anchor=east] at (-0.15,1.15) {gaz};
\draw[otMuted,line width=0.5pt] (-0.1,1.15) -- (0.55,1.0);
"""
    if corrige:
        s += (r"\node[legV,anchor=north west,align=left] at (2.55,0.75) {un gaz se forme :\\on suit la pression};" "\n"
              r"\draw[otGreenDark,line width=0.9pt,-{Stealth[length=2mm]}] (1.1,0.95) -- (1.1,1.6);" "\n")
    return s + r"\end{tikzpicture}"


FIGURES["a3_enonce"] = montage_pression()
FIGURES["a2_corrige"] = montage_pression(True)

# --------------------------------------------------------------- b2, b5 : catalyse (même état final)
OPT_CAT = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=61, ymin=0, ymax=5, xtick={0,10,...,60}, ytick={0,1,...,4}, "
           r"minor x tick num=1, " + _c.XT_MIN + ", " + _c.YP)
B5 = dict(cf=4.0, t12_sans=50.0, t12_avec=6.0)
POINTS["b5"] = B5
f_sans = lambda t: B5["cf"] * (1 - 2 ** (-t / B5["t12_sans"]))  # noqa: E731
f_avec = lambda t: B5["cf"] * (1 - 2 ** (-t / B5["t12_avec"]))  # noqa: E731
_base_cat = (courbe(serie(f_sans, 0, 60)) + courbe(serie(f_avec, 0, 60), r"otGreenDark,line width=1.3pt")
             + segment(0, 4, 60, 4, _c.GUIDE_G)
             + texte(24, 4.45, r"avec catalyseur", "legV,fill=white")
             + texte(0.8, 4.45, r"$[\mathrm{P}]_\mathrm{f} = 4{,}0$", "legG,fill=white")
             + texte(30, 0.5, r"sans catalyseur", "legN,fill=white"))
FIGURES["b2_corrige"] = tikz(axe(OPT_CAT, _base_cat))
FIGURES["b5_corrige"] = tikz(axe(OPT_CAT, _base_cat
    + segment(6, 0, 6, 2.0, _c.GUIDE_V) + point(6, 2.0)
    + segment(12, 0, 12, 3.0, _c.GUIDE_V) + point(12, 3.0)
    + texte(5.4, 2.4, r"$2{,}0$", "legV,fill=white", "east")
    + texte(13, 2.6, r"à $12$ min : $3{,}0$, pas fini", "legV,fill=white")))

# --------------------------------------------------------------- c5 : mesures et modèle d'ordre 1 (k = ln 1,5 / 10)
C5 = dict(c0=12.0, k=math.log(1.5) / 10, t=[0, 10, 20, 30], c=[12.0, 8.00, 5.33, 3.56])
C5["t12"] = LN2 / C5["k"]
POINTS["c5"] = C5
f_c5 = lambda t: C5["c0"] * math.exp(-C5["k"] * t)  # noqa: E731
OPT_C5 = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=46, ymin=0, ymax=13.5, xtick={0,10,...,40}, ytick={0,2,...,12}, "
          r"minor x tick num=1, " + _c.XT_MIN + ", " + _c.YR)
FIGURES["c5_corrige"] = tikz(axe(OPT_C5,
    courbe(serie(f_c5, 0, 45), r"otGreenDark,line width=1.1pt") + points(list(zip(C5["t"], C5["c"])))
    + segment(C5["t12"], 0, C5["t12"], 6.0, _c.GUIDE_V) + point(C5["t12"], 6.0)
    + point(40, f_c5(40))
    + texte(20, 11, r"modèle : $12{,}0\,\mathrm{e}^{-0{,}041\,t}$", "legV,fill=white")
    + texte(44, 5.0, r"$2{,}37$ à $40$ min", "legV,fill=white", "east")
    + texte(C5["t12"] + 0.8, 0.9, r"$t_{1/2} \approx 17$ min", "legV,fill=white")))
