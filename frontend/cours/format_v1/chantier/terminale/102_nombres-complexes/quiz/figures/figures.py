# -*- coding: utf-8 -*-
"""Figures du quiz « Nombres complexes : point de vue algébrique » (maths expertes, notion 102).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Plan complexe : outil et styles du cours (../../figures/figures.py : repere, \\pz). Coordonnées exactes
(POINTS, recoupées par verif_quiz.py) ; étiquettes hors des traits ; réponses en vert (corrigés).
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig102_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIN = _c.FIN
FIGURES = {}
POINTS = {}


def lab(x, y, texte, ancre, couleur="otNavy"):
    return rf"\node[lab,text={couleur},anchor={ancre}] at ({x},{y}) {{{texte}}};"


def nom_O():
    # O placé en bas à droite de l'origine : aucun tracé de ces figures ne passe par là
    return r"\node[lab,text=otMuted,anchor=north west] at (0.04,-0.04) {$O$};"


# --------------------------------------------------------------- a4 : z = 3 + 2i, son conjugué, son opposé
z = complex(3, 2)
POINTS["a4"] = {"z": z, "zb": z.conjugate(), "mz": -z}
FIGURES["a4_corrige"] = _c.repere(-4.3, 4.6, -3.0, 3.0, 0.62, grille=(-3, -2, 3, 2), O=False) + "\n".join([
    nom_O(),
    r"\draw[pointille] (3,2) -- (3,-2);",
    r"\draw[pointille] (3,2) -- (-3,-2);",
    r"\pz{3,2}", r"\pz[otGreenDark]{3,-2}", r"\pz[otGreenDark]{-3,-2}",
    lab(3.12, 2.05, r"$z = 3 + 2\mathrm{i}$", "south west"),
    lab(3.12, -2.05, r"$\overline{z} = 3 - 2\mathrm{i}$", "north west", "otGreenDark"),
    lab(-3.12, -2.05, r"$-z = -3 - 2\mathrm{i}$", "north east", "otGreenDark"),
]) + "\n" + FIN

# --------------------------------------------------------------- b4 : z² − 6z + 13 = 0, racines 3 ± 2i
POINTS["b4"] = [complex(3, -2), complex(3, 2)]
FIGURES["b4_corrige"] = _c.repere(-0.8, 5.2, -3.0, 3.0, 0.62, grille=(0, -2, 3, 2), O=False) + "\n".join([
    nom_O(),
    r"\draw[pointille] (3,2) -- (3,-2);",
    r"\pz[otGreenDark]{3,2}", r"\pz[otGreenDark]{3,-2}",
    lab(3.12, 2.05, r"$3 + 2\mathrm{i}$", "south west", "otGreenDark"),
    lab(3.12, -2.05, r"$3 - 2\mathrm{i}$", "north west", "otGreenDark"),
]) + "\n" + FIN

# --------------------------------------------------------------- c3 : z³ − 5z² + 11z − 15, racines 3, 1 ± 2i
POINTS["c3"] = [3, complex(1, 2), complex(1, -2)]
FIGURES["c3_corrige"] = _c.repere(-0.8, 4.4, -3.0, 3.0, 0.62, grille=(0, -2, 3, 2), O=False) + "\n".join([
    nom_O(),
    r"\draw[pointille] (1,2) -- (1,-2);",
    r"\pz[otGreenDark]{3,0}", r"\pz[otGreenDark]{1,2}", r"\pz[otGreenDark]{1,-2}",
    lab(3.1, -0.08, r"$3$", "north west", "otGreenDark"),
    lab(1.12, 2.05, r"$1 + 2\mathrm{i}$", "south west", "otGreenDark"),
    lab(1.12, -2.05, r"$1 - 2\mathrm{i}$", "north west", "otGreenDark"),
]) + "\n" + FIN

# --------------------------------------------------------------- épreuve : A(2), B(1 + 3i), C(1 − 3i), AB = AC
A, B, C = complex(2, 0), complex(1, 3), complex(1, -3)
POINTS["ex"] = {"A": A, "B": B, "C": C}


def marque(P, Q, L=0.18):
    """Petit trait de codage perpendiculaire au milieu de [PQ]."""
    m = (P + Q) / 2
    d = (Q - P) / abs(Q - P)
    n = complex(-d.imag, d.real) * L
    return rf"\draw[otGreenDark,line width=1pt] ({(m - n).real:.4f},{(m - n).imag:.4f}) -- ({(m + n).real:.4f},{(m + n).imag:.4f});"


FIGURES["x7_corrige"] = _c.repere(-0.8, 3.6, -3.7, 3.7, 0.6, grille=(0, -3, 2, 3), O=False) + "\n".join([
    nom_O(),
    r"\draw[otNavy,line width=0.9pt] (1,3) -- (1,-3);",
    r"\draw[otGreenDark,line width=1.2pt] (2,0) -- (1,3) (2,0) -- (1,-3);",
    marque(A, B), marque(A, C),
    r"\pz{2,0}", r"\pz{1,3}", r"\pz{1,-3}",
    lab(2.12, 0.08, r"$A$", "south west"),
    lab(0.88, 3.05, r"$B$", "south east"),
    lab(0.88, -3.05, r"$C$", "north east"),
    r"\node[lab,text=otGreenDark,anchor=west] at (2.25,1.6) {$AB = AC = \sqrt{10}$};",
]) + "\n" + FIN
