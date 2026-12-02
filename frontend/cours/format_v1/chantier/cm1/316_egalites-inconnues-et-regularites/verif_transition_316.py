# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_316.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : égalités, nombres cachés, programmes et suites recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig316", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_alternance"] == [40, 46, 44, 50, 48, 54, 52, 58], "cours : suite alternée +6 / -2")
C.ok(T["cours_deux_regles"] == ([9, 12, 15], [12, 24, 48]), "cours : deux règles après 3 ; 6")
C.ok(T["4347_q2"] == (32, 33) and T["4347_q3"] == (12, 16), "4347 : balance et chaîne de Lou")
C.ok(T["4348_q2"] == (17, 148) and T["4348_q3"] == (12, 48), "4348 : nombres cachés")
C.ok(T["4350_q2"] == (15, 40) and T["4350_q3"] == (16, 6), "4350 : remonter et ordre")
C.ok(T["4351_q1"][-3:] == [28, 33, 38] and T["4351_q3"] == ([12, 16, 20], [16, 32, 64]), "4351 : suites")
C.ok(T["4354_q3"] == [60, 64, 68, 72], "4354 : deux places, +4")
C.ok(T["4355_q1"] == (9, 22) and T["4357_q3"] == (9, 86), "4355 et 4357 : triangle et boîtes")
C.ok(T["4358_q1"] == 14 and T["4359_q3"] == 31, "4358 et 4359 : boîte et allumettes")
s = [60]
for k in range(10):
    s.append(s[-1] + (7 if k % 2 == 0 else -3))
C.ok(s[10] == 80 and s[7:10] == [79, 76, 83], "4354 : onzième terme et suivants")
C.ok(8 + 9 * 5 == 53 and 2 * 3 ** 6 == 1458 and (46 - 4) // 3 + 1 == 15, "4351 et 4359 : rangs éloignés")
C.ok(sum(range(1, 9)) == 36 and sum(range(1, 7)) == 21, "4360 : motifs triangulaires")
C.ok([n * 9 + 5 for n in (5, 6, 8, 10)] == [50, 59, 77, 95] and 5 * 14 + 2 * 10 == 90, "4357 et 4358 : tableau et masse")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
