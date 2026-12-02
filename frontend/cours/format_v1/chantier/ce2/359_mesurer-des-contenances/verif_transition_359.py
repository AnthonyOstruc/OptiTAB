# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_359.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : contenances recalculées indépendamment en centilitres.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig359", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)
for nom in ("cours_360.txt", "fiche_298.txt", "exercices.txt"):
    s = (ICI / nom).read_text(encoding="utf-8")
    C.ok(not any(chr(c) in s for c in range(1, 9)), nom + " : aucun caractère de contrôle")

C.ok(T["cours_tr_regrouper"] == (5, 20) and T["cours_tr_verres"] == 6, "cours")
C.ok(T["4842_q2"] == 400 and T["4842_q3"] == (60, 20) and 100 // 50 == 2, "4842")
C.ok(T["4843_q1"] == 100 and 3 * 20 == 60 and 100 - 40 == 60, "4843")
C.ok(T["4844_q1"] == (7, 80) and T["4844_q3"] == 780 and 345 - 300 == 45, "4844")
C.ok(T["4845_q1"] is True and T["4845_q2"] is True and 200 + 5 < 250 and 4 * 10 < 45, "4845")
C.ok(T["4846_q1"] == (75, 100, 80, 200) and T["4846_q3"] == 5 and 80 < 9 * 10 < 100, "4846")
C.ok(T["4847_q3"] == 25 and 4 * 25 == 100 and 200 // 25 == 8, "4847")
C.ok(T["4848_q3"] == (1, 75) and 300 - 125 - 75 == 100, "4848")
C.ok(T["4849_q1"] == "arrosoir" and T["4849_q2"] == "10 L", "4849")
C.ok(T["4850_q3"] == ("A", "C", "B"), "4850")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
