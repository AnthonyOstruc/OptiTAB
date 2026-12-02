# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_299.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py), recalculées ici en fractions exactes.
import importlib.util as _ilu
import sys
from fractions import Fraction as Q
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig299", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def d(s):
    return Q(s.replace(",", "."))


C.ok(T["cours_estimer"] == (22, d("21,35")), "cours : 12,75 + 8,6 = 21,35, estimation 22")
C.ok(T["cours_rangs_div"] == [d("6,3"), d("0,63"), d("0,063")], "cours : 63 ÷ 10, 100, 1 000")
C.ok(T["cours_fois5"] == (24, 12, 12), "cours : 2,4 × 5 = 12")
C.ok(T["cours_mul_dixiemes"] == (3024, d("302,4"), d("302,4")), "cours : 12,6 × 24 = 302,4")
C.ok(T["4018_enonce"] == 5 and T["4022_enonce"] == 140, "énoncés")
C.ok(T["4012_q1"] == 300, "4012 : estimation 300 cm")
C.ok(T["4018_q1"] == (d("6,4"), 64) and T["4018_q3"] == d("0,464"), "4018 : 6,4 et 0,464")
C.ok(T["4022_q1"] == (d("12,7"), d("6,8")), "4022 : 12,7 et 6,8")
C.ok(T["4026_q1"] == (68, 34) and T["4026_q2"] == (124, 62), "4026 : 34 m et 62 €")
C.ok(T["4031_q2"] == (d("20,7"), 35), "4031 : 20,70 € et 35 €")
C.ok(T["4025_q1"] == d("6,35"), "4025 : 6,35 kg")
for k in ("tr4018_enonce", "tr4022_enonce"):
    C.ok("otGreenDark" not in FIG.FIGURES[k], f"{k} : aucune réponse dans l'énoncé")
C.fin()
