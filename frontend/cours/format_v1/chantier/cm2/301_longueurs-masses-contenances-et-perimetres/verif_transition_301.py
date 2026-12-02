# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_301.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py), recalculées ici en fractions exactes.
import importlib.util as _ilu
import sys
from fractions import Fraction as Q
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig301", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_conv_long"] == 1200 and T["cours_conv_masse"] == 2500, "cours : 1,2 km = 1 200 m ; 2,5 kg = 2 500 g")
C.ok(T["cours_conv_cont"] == (150, 1500), "cours : 1,5 L = 150 cL = 1 500 mL")
C.ok(T["cours_carre"] == 20 and T["cours_couper"] == (150, 50), "cours : carré et ruban")
C.ok(T["cours_comparer"] == [750, 800, 820], "cours : 75 cm < 0,8 m < 820 mm")
C.ok(T["4060_enonce"] == (1200, 300, 80) and T["4063_enonce"] == (450, 6, 55) and T["4053_enonce"] == 3, "énoncés")
C.ok(T["4053_q3"] == (True, True), "4053 : 7,8 m plausible, 78 m non")
C.ok(T["4054_q2"] == Q(52, 10) and T["4054_q3"] == 4, "4054 : 5,2 cm et 4 mm de plus")
C.ok(T["4058_q1"] == 15, "4058 : triangle 15 cm")
C.ok(T["4060_q2"] == (Q(24, 10), 240) and T["4060_q3"] == (Q(35, 10), True), "4060 : sangle et vis")
C.ok(T["4063_q1"] == [450, 550, 600] and T["4063_q2"] == (1050, Q(105, 100)) and T["4063_q3"] == 70, "4063 : masses")
C.ok(T["4064_q3"] == (230, 20), "4064 : il manque 20 L")
C.ok(T["4069_q1"] == 285 and T["4070_q1"] == (4150, Q(415, 100)), "4069 et 4070")
C.ok(T["4071_q1"] == (6, 600) and T["4073_q1"] == (42, 41), "4071 et 4073")
for k in ("tr4053_enonce", "tr4060_enonce", "tr4063_enonce"):
    C.ok("otGreenDark" not in FIG.FIGURES[k], f"{k} : aucune réponse dans l'énoncé")
C.fin()
