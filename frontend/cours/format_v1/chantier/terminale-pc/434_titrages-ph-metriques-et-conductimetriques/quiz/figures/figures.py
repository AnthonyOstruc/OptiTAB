# -*- coding: utf-8 -*-
"""Figures du quiz « Titrages pH-métriques et conductimétriques » (physique-chimie Terminale, notion 434).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils, styles et modèles chimiques du cours (../../figures/figures.py et chimie_434.py) : toutes les courbes sont
CALCULÉES (électroneutralité exacte, loi de Kohlrausch avec la dilution). Données dans POINTS, recoupées par
verif_quiz.py ; réponses en vert ; énoncés sans réponse ; aucun texte sur un trait.
"""
import importlib.util
import sys
from pathlib import Path

_DOS = Path(__file__).resolve().parents[2] / "figures"
sys.path.insert(0, str(_DOS))
_spec = importlib.util.spec_from_file_location("fig434_cours", _DOS / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
from chimie_434 import derivee, droite, intersection, ph_acide_par_soude, serie, sigma_mS_cm  # noqa: E402

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}
tikz, axe, courbe_ph, nb = _c.tikz, _c.axe, _c.courbe_ph, _c.nb

# --------------------------------------------------------------- b3 : acide benzoïque (pKa 4,20) par la soude, dérivée
B3 = dict(va=20.0, ca=1.30e-2, cb=2.00e-2, pka=4.20)          # VE = 13,0 mL
fb3 = lambda v: ph_acide_par_soude(v, B3["va"], B3["ca"], B3["cb"], B3["pka"])  # noqa: E731
PTS_B3 = serie(fb3, 20, 0.1)
DER_B3 = derivee(PTS_B3)
POINTS["b3"] = dict(B3, ve=13.0, pts=PTS_B3, der=DER_B3)
FIGURES["b3_enonce"] = _c.ph_et_derivee(PTS_B3, DER_B3, 20, "0,2,...,20", 13.0, 20, "0,5,10,15", corrige=False)
FIGURES["b3_corrige"] = _c.ph_et_derivee(PTS_B3, DER_B3, 20, "0,2,...,20", 13.0, 20, "0,5,10,15",
                                         phe=fb3(13.0), ve_txt=r"$V_\mathrm{E} = 13{,}0$ mL")
# Légende « maximum pour… » retirée du panneau de la dérivée (elle tombait sur le quadrillage) ; la valeur de V_E
# est écrite en bas du panneau du pH, à droite du pointillé vert, là où la courbe ne passe pas (pH > 3 partout).
_lignes = FIGURES["b3_corrige"].split("\n")
_lignes = [l for l in _lignes if "maximum pour" not in l]
assert len(_lignes) == len(FIGURES["b3_corrige"].split("\n")) - 1
FIGURES["b3_corrige"] = "\n".join(_lignes).replace(
    "\\end{axis}",
    "\\node[et,anchor=south west,text=otGreenDark] at (axis cs:13.3,0.3) {$V_\\mathrm{E} = 13{,}0$ mL};\n\\end{axis}", 1)

# --------------------------------------------------------------- c3 : acide nitrique (10,0 mL + 190 mL d'eau) par la potasse
# Concentration « vraie » réglée pour que l'intersection des deux droites (dilution comprise) tombe sur 8,4 mL,
# entre deux mesures (aucun point de mesure caché sous le point d'équivalence).
C3 = dict(va=10.0, ca=0.0852, cb=0.100, eau=190.0)


def sigma_c3(v):
    n0, nk = C3["ca"] * C3["va"], C3["cb"] * v
    return sigma_mS_cm({"H3O+": max(n0 - nk, 0.0), "NO3-": n0, "K+": nk, "HO-": max(nk - n0, 0.0)},
                       C3["va"] + C3["eau"] + v)


SIG_C3 = [(float(v), sigma_c3(v)) for v in range(17)]
D31 = droite([p for p in SIG_C3 if p[0] <= 6])
D32 = droite([p for p in SIG_C3 if p[0] >= 11])
VE3 = intersection(D31, D32)
POINTS["c3"] = dict(C3, pts=SIG_C3, d1=D31, d2=D32, ve=VE3)
OPT_C3 = (r"width=6.5cm, height=4.8cm, xmin=0, xmax=16, ymin=0, ymax=2.15, xtick={0,2,...,16}, ytick={0,0.4,...,1.6}, "
          r"minor x tick num=1, minor y tick num=1, " + _c.XV + ", " + _c.YS
          + r", yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}")
FIGURES["c3_enonce"] = tikz(axe(OPT_C3, _c.points_sigma(SIG_C3)))
FIGURES["c3_corrige"] = tikz(axe(OPT_C3,
    _c.droite_trace(D31, 0, 9.8) + _c.droite_trace(D32, 7.0, 16) + _c.points_sigma(SIG_C3)
    + f"\\draw[{_c.GUIDE_V}] (axis cs:{VE3[0]:.3f},{VE3[1]:.3f}) -- (axis cs:{VE3[0]:.3f},0);\n"
    + f"\\fill[otGreenDark] (axis cs:{VE3[0]:.3f},{VE3[1]:.3f}) circle (2.2pt);\n"
    + f"\\node[et,anchor=south west,text=otGreenDark] at (axis cs:{VE3[0] + 0.25:.2f},0.04) {{$V_\\mathrm{{E}} = 8{{,}}4$ mL}};\n"))

# --------------------------------------------------------------- épreuve : acide sulfamique (fort) par la soude, tangentes
EX = dict(va=20.0, ca=0.0505, cb=0.100)                     # VE = 10,1 mL
fex = lambda v: ph_acide_par_soude(v, EX["va"], EX["ca"], EX["cb"])  # noqa: E731
PTS_EX = serie(fex, 20, 0.05)
OPT_EX = (r"width=6.6cm, height=5.2cm, xmin=0, xmax=20, ymin=0, ymax=14, xtick={0,2,...,20}, ytick={0,2,...,12}, "
          r"minor x tick num=1, minor y tick num=1, " + _c.XV + ", " + _c.YPH)
FIGURES["ex_enonce"] = tikz(axe(OPT_EX, courbe_ph(PTS_EX)))
_t, TEX = _c.construction_tangentes(PTS_EX, 10.1, xs=(3.0, 3.0))
POINTS["ex"] = dict(EX, pts=PTS_EX, tang=TEX)
FIGURES["x3_corrige"] = tikz(axe(OPT_EX,
    courbe_ph(PTS_EX) + _t
    + f"\\node[et,anchor=south west,text=otGreenDark] at (axis cs:{TEX['ve'] + 0.3:.2f},0.2) {{$V_\\mathrm{{E}} = 10{{,}}1$ mL}};\n"
    + f"\\node[et,anchor=south west,text=otGreenDark] at (axis cs:0.3,{TEX['phe'] + 0.12:.2f}) {{$\\mathrm{{pH_E}} \\approx {nb(TEX['phe'], 1)}$}};\n"
    + f"\\node[et,anchor=west,text=otGreenDark] at (axis cs:{TEX['ve'] + 0.5:.2f},{TEX['phe'] - 0.35:.2f}) {{$E$}};\n"))

# ====================================================================== schémas ajoutés (consigne du 02/12 : schémas
# nécessaires dans les énoncés et les corrigés de physique-chimie)

# a4 : étapes de la dilution (verrerie du cours), volume prélevé et fiole en vert
FIGURES["a4_corrige"] = _c.dilution(True, r"$V_0$", r"fiole jaugée\\complétée au trait")

# b2 : mesures resserrées au voisinage du saut (titrage de l'acide benzoïque de b3)
_vb2 = [float(v) for v in range(0, 12)] + [round(11 + 0.2 * i, 1) for i in range(1, 20)] + [float(v) for v in range(15, 21)]
PTS_B2 = [(v, fb3(v)) for v in _vb2]
POINTS["b2"] = _vb2
OPT_B2 = (r"width=6.6cm, height=4.9cm, xmin=0, xmax=20, ymin=0, ymax=14, xtick={0,2,...,20}, ytick={0,2,...,12}, "
          r"minor x tick num=1, minor y tick num=1, " + _c.XV + ", " + _c.YPH)
FIGURES["b2_corrige"] = tikz(axe(OPT_B2,
    r"\addplot[only marks, mark=*, mark size=1.3pt, otNavy] coordinates {" + _c.coords(PTS_B2, "{:.2f}", "{:.3f}") + "};\n"
    + r"\draw[otGreenDark,line width=0.9pt] (axis cs:11,2.4) -- (axis cs:11,3.1) (axis cs:11,2.75) -- (axis cs:14.8,2.75) "
      r"(axis cs:14.8,2.4) -- (axis cs:14.8,3.1);" "\n"
    + r"\node[et,anchor=north,text=otGreenDark,fill=white] at (axis cs:12.9,1.85) {ajouts de $0{,}2$ mL};" "\n"))

# b4 : zones de virage et pH à l'équivalence (une colonne par indicateur)
_ZB4 = [("hélian-\\\\thine", 3.1, 4.4, "otOrange!55", 3.8), ("rouge de\\\\méthyle", 4.2, 6.2, "otRed!30", 5.3),
        ("BBT", 6.0, 7.6, "cyan!35!otGreen!45", 7.0), ("phénol-\\\\phtaléine", 8.2, 10.0, "magenta!28", 8.7)]
POINTS["b4"] = [(lo, hi, phe) for _, lo, hi, _, phe in _ZB4]
_o = [r"\begin{tikzpicture}[x=1cm,y=0.36cm]",
      r"\draw[otInk,line width=0.7pt,-{Stealth[length=2mm]}] (0,0) -- (0,14.8);",
      r"\node[leg,anchor=south] at (0,15.0) {pH};"]
for p in range(0, 15, 2):
    _o.append(f"\\draw[otInk,line width=0.6pt] (-0.08,{p}) -- (0.08,{p}); \\node[leg,anchor=east] at (-0.12,{p}) {{{p}}};")
for i, (nom, lo, hi, coul, phe) in enumerate(_ZB4):
    x0 = 0.45 + 1.45 * i
    _o.append(f"\\fill[{coul}] ({x0},{lo}) rectangle ({x0 + 0.9},{hi});")
    _o.append(f"\\draw[otInk!60,line width=0.4pt] ({x0},{lo}) rectangle ({x0 + 0.9},{hi});")
    _o.append(f"\\node[leg,anchor=north,align=center,font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] at ({x0 + 0.45},-0.5) {{{nom}}};")
for i, (nom, lo, hi, coul, phe) in enumerate(_ZB4):
    x0 = 0.45 + 1.45 * i
    _o.append(f"\\draw[otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt] (0,{phe}) -- (6.2,{phe});")
    _o.append(f"\\fill[otGreenDark] ({x0 + 0.45},{phe}) circle (2.4pt);")
    _o.append(f"\\node[legV,anchor=west] at (6.3,{phe}) {{${str(phe).replace('.', '{,}')}$}};")
_o.append(r"\end{tikzpicture}")
FIGURES["b4_corrige"] = "\n".join(_o)

# b5 : quantités de matière au cours du titrage (n0 = 0,300 mmol, soude à 0,0500 mol/L, VE = 6,00 mL)
FIGURES["b5_corrige"] = _c.quantites(
    0.300, 0.050, 10.6, [(_c.ROUGE, "max(0.3-0.05*x,0)"), (_c.BLEU, "max(0.05*x-0.3,0)"), (_c.VERT, "0.05*x"),
                       (_c.ORANGE, "0.3")],
    6.0, "0,2,4,6,8,10", "0,0.1,0.2,0.3,0.4,0.5", 0.6, vert=True,
    etiquettes=[(10.75, 0.53, "west", r"\cm{Na+}", "otGreenDark"), (10.75, 0.3, "west", r"\cm{Cl-}", "otOrange!80!black"),
                (10.75, 0.13, "west", r"\cm{HO-}", "otNavy"), (0.2, 0.2, "north west", r"\cm{H3O+}", "otRed!85!black")])
FIGURES["b5_corrige"] = FIGURES["b5_corrige"].replace("\\end{axis}",
    "\\fill[otGreenDark] (axis cs:4,0.1) circle (2.2pt);\n\\fill[otGreenDark] (axis cs:4,0.2) circle (2.2pt);\n"
    "\\fill[otGreenDark] (axis cs:8,0.1) circle (2.2pt);\n\\end{axis}", 1)

# c1 (et c4) : pentes de la courbe conductimétrique de c3, justifiées par les ions
FIGURES["c1_corrige"] = tikz(axe(OPT_C3,
    _c.droite_trace(D31, 0, 9.8) + _c.droite_trace(D32, 7.0, 16) + _c.points_sigma(SIG_C3)
    + r"\node[et,anchor=north west,text=otGreenDark,fill=white,align=left] at (axis cs:2.0,2.1) {avant $E$ : \cm{H3O+}\\remplacé par \cm{K+}};" "\n"
    + r"\node[et,anchor=north east,text=otGreenDark,fill=white,align=left] at (axis cs:15.9,2.1) {après $E$ : \cm{K+}\\et \cm{HO-} s'ajoutent};" "\n"))

# c2 : montage conductimétrique du cours, grand volume d'eau en vert
FIGURES["c2_corrige"] = _c.montage("sigma", "cours").replace("\\end{tikzpicture}",
    "\\draw[otGreenDark,line width=0.8pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (1.4,0.72) -- (1.4,2.38);\n"
    "\\node[legV,anchor=north,align=center] at (0.4,-0.15) {environ $200$ mL dans le bécher :\\\\le volume reste presque constant};\n"
    "\\end{tikzpicture}")

# x2 : zones de virage sur la courbe de l'épreuve ; le BBT contient pH_E = 7,0
FIGURES["x2_corrige"] = _c.indicateurs(
    PTS_EX, 10.1, fex(10.1),
    r"width=5.6cm, height=5.0cm, xmin=0, xmax=20, ymin=0, ymax=14, xtick={0,5,10,15,20}, ytick={0,2,...,12}, "
    r"minor x tick num=4, minor y tick num=1, " + _c.XV + ", " + _c.YPH, 20, (3.75, 6.8, 9.75), vert_phe=True,
    choisi="bleu")

# x6 : quantités dans l'épreuve (1,01 mmol d'acide, soude à 0,100 mol/L) ; excès de HO- à 15,0 mL
FIGURES["x6_corrige"] = _c.quantites(
    1.01, 0.100, 16.6, [(_c.ROUGE, "max(1.01-0.1*x,0)"), (_c.BLEU, "max(0.1*x-1.01,0)"), (_c.VERT, "0.1*x"),
                      (r"otOrange!90!black, line width=1.35pt", "min(0.1*x,1.01)")],
    10.1, "0,2,4,6,8,10,12,14,16", "0,0.5,1,1.5", 1.85, vert=True, w="6.3cm",
    etiquettes=[(16.8, 1.66, "west", r"\cm{Na+}", "otGreenDark"), (16.8, 1.01, "west", r"\cm{H2NSO3-}", "otOrange!80!black"),
                (16.8, 0.62, "west", r"\cm{HO-}", "otNavy"), (0.3, 1.06, "south west", r"\cm{H2NSO3H}", "otRed!85!black")])
FIGURES["x6_corrige"] = FIGURES["x6_corrige"].replace("\\end{axis}",
    "\\draw[otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt] (axis cs:15,0) -- (axis cs:15,0.49);\n"
    "\\fill[otGreenDark] (axis cs:15,0.49) circle (2.2pt);\n"
    "\\node[et,anchor=south east,text=otGreenDark,fill=white] at (axis cs:14.9,0.7) {$0{,}49$ mmol};\n\\end{axis}", 1)
