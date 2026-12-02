# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_362.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : heures et minutes recalculées ; nouveaux cadrans hors SPECS.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig362", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)
for nom in ("cours_363.txt", "fiche_301.txt", "exercices.txt"):
    s = (ICI / nom).read_text(encoding="utf-8")
    C.ok(not any(chr(c) in s for c in range(1, 9)), nom + " : aucun caractère de contrôle")
C.ok(sum(len(v) for v in FIG.SPECS.values()) == 57, "les cadrans ajoutés ne changent pas les 57 cadrans d'origine")
C.ok(not any(n in FIG.SPECS for n in FIG.NOUVELLES), "aucune figure ajoutée dans SPECS")

C.ok(T["cours_tr_lire"] == (9, 25, 25) and T["cours_tr_graduations"] == 38, "cours : lecture")
C.ok(T["cours_tr_petite"] == ((3, 10), (3, 50)) and T["cours_tr_ajouter12"] == (17, 22), "cours : petite aiguille et après-midi")
C.ok(T["4869_q1"] == 20 and 10 * 5 + 2 == 52, "4869")
C.ok(T["4870_q1"] == 42 and T["4870_q3"] == "15:42" and 5 * 5 + 3 == 28 and 4 + 12 == 16, "4870")
C.ok(T["4871_q1"] == 25 and T["4871_q3"] is True and 7 * 5 == 35, "4871")
C.ok(T["4872_q1"] == 3 and 8 * 5 + 3 == 43, "4872")
C.ok(T["4873_q1"] == 45 and T["4873_q2"] == 40 and 60 - 10 == 50, "4873")
C.ok(T["4874_q1"] == 14 and T["4874_q2"] == 19 and 8 + 12 == 20, "4874")
C.ok(T["4875_q1"] == 55 and 60 - 55 == 5 and 11 + 12 == 23, "4875")
C.ok(T["4876_q1"] == "sept heures et quart" and T["4876_q2"] == "neuf heures et demie" and 60 - 45 == 15, "4876")
C.ok(T["4877_q1"] == 50 and T["4877_q2"] == "près du 5" and 6 * 5 == 30, "4877")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
