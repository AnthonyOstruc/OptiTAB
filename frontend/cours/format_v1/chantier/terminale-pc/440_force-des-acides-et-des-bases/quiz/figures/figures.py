# -*- coding: utf-8 -*-
"""Figures du quiz « Force des acides et des bases » (physique-chimie Terminale, notion 440).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils du cours (../../figures/figures.py et acides_440.py : prédominance, distribution, dilution d'un acide fort).
Données dans POINTS, recoupées par verif_quiz.py ; réponses en vert.
"""
import importlib.util
import sys
from pathlib import Path

_DOS = Path(__file__).resolve().parents[2] / "figures"
sys.path.insert(0, str(_DOS))
_spec = importlib.util.spec_from_file_location("fig440_cours", _DOS / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}
nb = _c.nb

# --------------------------------------------------------------- a2 : diluer un acide fort (cours), +1 unité par dilution ×10
FIGURES["a2_corrige"] = _c.FIGURES["c_fort_faible"].replace(
    r"\end{axis}",
    r"\node[leg,text=otGreenDark,anchor=west,fill=white] at (axis cs:9.5e-2,4.5) {fort : $+1$ par dilution $\times 10$};"
    "\n" r"\end{axis}")

# --------------------------------------------------------------- b4, b5 : échelle de pKa des quatre couples
COUPLES = [(3.2, r"\cm{HNO2}", r"\cm{NO2-}", "acide nitreux"), (4.9, r"\cm{C2H5COOH}", r"\cm{C2H5COO-}", "acide propanoïque"),
           (6.4, r"\cm{CO2,H2O}", r"\cm{HCO3-}", "dioxyde de carbone"), (9.2, r"\cm{NH4+}", r"\cm{NH3}", "ion ammonium")]
POINTS["b4"] = [pk for pk, *_ in COUPLES]
u = 0.62
_o = [r"\begin{tikzpicture}[x=1cm,y=1cm]",
      rf"\draw[otMuted,line width=0.8pt,-{{Stealth[length=2.4mm]}}] (0,1.4) -- (0,{10.3 * u:.2f});",
      rf"\node[leg,anchor=south] at (0,{10.32 * u:.2f}) {{$\mathrm{{p}}K_{{\mathrm{{A}}}}$}};",
      rf"\node[legN,anchor=south] at (-1.3,{10.32 * u:.2f}) {{acides}};",
      rf"\node[legO,anchor=south] at (1.3,{10.32 * u:.2f}) {{bases}};"]
for pk, ac, ba, _nom in COUPLES:
    y = pk * u
    _o += [rf"\draw[otInk!70,line width=0.7pt] (-0.12,{y:.2f}) -- (0.12,{y:.2f});",
           rf"\node[legN,anchor=east] at (-0.25,{y:.2f}) {{{ac}}};",
           rf"\node[legO,anchor=west] at (0.25,{y:.2f}) {{{ba}}};",
           rf"\node[leg,text=otMuted,anchor=west] at (2.35,{y:.2f}) {{{nb(pk)}}};"]
_o += [rf"\draw[otGreenDark,line width=1.0pt,-{{Stealth[length=2.4mm]}}] (-2.85,{9.4 * u:.2f}) -- (-2.85,{2.9 * u:.2f});",
       rf"\node[legV,rotate=90,anchor=south] at (-2.95,{6.15 * u:.2f}) {{acide plus fort}};",
       rf"\draw[otGreenDark,line width=1.0pt,-{{Stealth[length=2.4mm]}}] (3.25,{2.9 * u:.2f}) -- (3.25,{9.4 * u:.2f});",
       rf"\node[legV,rotate=90,anchor=north] at (3.35,{6.15 * u:.2f}) {{base plus forte}};",
       r"\end{tikzpicture}"]
FIGURES["b4_corrige"] = "\n".join(_o)

# --------------------------------------------------------------- c3, c4 : acide nitreux, pKa = 3,2
PKA_NO2 = 3.2
POINTS["c3"] = dict(pka=PKA_NO2, ph=2.2)
FIGURES["c3_corrige"] = _c.distribution(PKA_NO2, r"\cm{HNO2}", r"\cm{NO2-}", 0, 7, "0,1,...,7",
                                        lectures=(2.2,), vert_pka=True, pos_a=1.4, pos_b=5.6)
FIGURES["c4_corrige"] = _c.predominance([PKA_NO2], [r"\cm{HNO2}", r"\cm{NO2-} prédomine"], ["zA", "zB"], vert=True)

# --------------------------------------------------------------- épreuve : acide ascorbique (vitamine C), pKa = 4,1
EX = dict(pka=4.1, c=1.0e-2, ph=3.07, ph_estomac=1.5, ph_x6=4.6)
POINTS["ex"] = EX
_dist = dict(pka=EX["pka"], nom_a=r"acide AH", nom_b=r"ion ascorbate A$^-$", xmin=0, xmax=8, xtick="0,1,...,8",
             pos_a=1.6, pos_b=6.4)
FIGURES["ex_enonce"] = _c.distribution(**_dist)
FIGURES["x5_corrige"] = _c.distribution(**_dist, lectures=(EX["ph_estomac"],), vert_pka=True)
FIGURES["x6_corrige"] = _c.distribution(**_dist, lectures=(EX["ph_x6"],), vert_pka=True)
