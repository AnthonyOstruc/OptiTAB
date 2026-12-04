# -*- coding: utf-8 -*-
"""Figures du quiz « Électrolyse et stockage de l'énergie » (physique-chimie Terminale, notion 441).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils du cours (../../figures/figures.py : electrolyseur(), eau(), panneau(), chaine_valeurs()). Énoncés : montages
sans réponse ; corrigés : électrodes, demi-équations, électrons et produits en vert.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig441_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}
V = "otGreenDark"
electrolyseur, bulles, depot = _c.electrolyseur, _c.bulles, _c.depot

# --------------------------------------------------------------- a3 : électrolyse du chlorure d'étain(II), graphite
_sn = dict(nom_g=r"électrode A", nom_d=r"électrode B", sol=r"solution de \cm{Sn^2+}, \cm{Cl-}")
FIGURES["a3_enonce"] = electrolyseur(**_sn)
FIGURES["a3_corrige"] = electrolyseur(
    r"A : anode", r"B : cathode", _sn["sol"], electrons=True, coul_e=V,
    annot=(bulles(-0.85, 0.5, 1.5) + depot(0.85, 0.45, 1.55, "otMuted!80!black")
           + r"\node[leg,text=otGreenDark,anchor=north,align=left] at (0,-0.6) {anode (borne $+$) : \cm{2 Cl- -> Cl2 + 2 e-}\\"
             r"cathode (borne $-$) : \cm{Sn^2+ + 2 e- -> Sn}};" "\n"))

# --------------------------------------------------------------- b4, b5 : électrolyse de l'eau, I = 1,5 A pendant 20 min
B5 = dict(I=1.5, dt=1200, F=96500, Vm=24.0)
B5["ne"] = B5["I"] * B5["dt"] / B5["F"]
B5["VH2"] = B5["ne"] / 2 * B5["Vm"]
B5["VO2"] = B5["ne"] / 4 * B5["Vm"]
POINTS["b5"] = B5
FIGURES["b5_corrige"] = _c.eau(r"\cm{H2} : $0{,}22$ L", r"\cm{O2} : $0{,}11$ L").replace(
    r"\end{tikzpicture}",
    r"\node[leg,text=otGreenDark,anchor=north,align=center] at (0,-1.25) {même nombre d'électrons aux deux électrodes :\\"
    r"$V(\ce{H2}) = 2\,V(\ce{O2})$};" "\n" r"\end{tikzpicture}")

# --------------------------------------------------------------- c1 : accumulateur, décharge et charge (cours)
FIGURES["c1_corrige"] = _c.FIGURES["c_accumulateur"].replace(
    r"\end{tikzpicture}",
    r"\node[leg,text=otGreenDark,anchor=north,align=center] at (2.2,-1.35) {en charge, le chargeur force\\la transformation inverse : électrolyse};"
    "\n" r"\end{tikzpicture}")

# --------------------------------------------------------------- c5 : filière dihydrogène, rendements 75 %, 90 %, 55 %
POINTS["c5"] = [0.75, 0.90, 0.55]
FIGURES["c5_corrige"] = _c.chaine_valeurs(POINTS["c5"], "otGreenDark", vert=True)

# --------------------------------------------------------------- épreuve : nickelage d'une pièce d'acier
EX = dict(I=0.80, dt=45 * 60, F=96500, M=58.7, rf=0.92, S=25.0, rho=8.9)
EX["ne"] = EX["I"] * EX["dt"] / EX["F"]
EX["m"] = EX["ne"] / 2 * EX["M"]
EX["m_reel"] = EX["rf"] * EX["m"]
EX["e_um"] = EX["m_reel"] / (EX["rho"] * EX["S"]) * 1e4
POINTS["ex"] = EX
_ni = dict(nom_g=r"lame\\de nickel", nom_d=r"pièce\\d'acier", sol=r"solution de \cm{Ni^2+}, \cm{SO4^2-}",
           liquide="otGreen!16", medaille=True)
FIGURES["ex_enonce"] = electrolyseur(**_ni, signes=("", ""))
FIGURES["x1_corrige"] = electrolyseur(**_ni, signes=("+", "−"), couleur_signes=V, electrons=True, coul_e=V,
                                      annot=r"\node[leg,text=otGreenDark,anchor=north] at (0,-0.6) {la pièce, reliée à la borne $-$, est la cathode};" "\n")
FIGURES["x3_corrige"] = electrolyseur(
    **_ni, signes=("+", "−"), electrons=True, coul_e=V,
    annot=(depot(0.85, 0.35, 0.9, "otMuted!80!black")
           + r"\node[leg,text=otGreenDark,anchor=north,align=left] at (0,-0.6) {anode : \cm{Ni -> Ni^2+ + 2 e-} (la lame s'use)\\"
             r"cathode : \cm{Ni^2+ + 2 e- -> Ni} (dépôt)};" "\n"))
