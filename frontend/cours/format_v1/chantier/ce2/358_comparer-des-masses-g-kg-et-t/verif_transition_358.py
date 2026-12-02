# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_358.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : masses recalculées indépendamment en grammes.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig358", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)
for nom in ("cours_359.txt", "fiche_297.txt", "exercices.txt"):
    s = (ICI / nom).read_text(encoding="utf-8")
    C.ok(not any(chr(c) in s for c in range(1, 9)), nom + " : aucun caractère de contrôle")

C.ok(T["cours_tr_regrouper"] == (3, 420) and T["cours_tr_zeros"] == (1005, 1500), "cours")
C.ok(T["4833_q2"] == 3000 and T["4833_q3"] == 5000 and 2000 // 500 == 4, "4833")
C.ok(T["4834_q1"] == (6, 450) and T["4834_q3"] == (6450, 3080) and 2305 - 2000 == 305, "4834")
C.ok(T["4835_q1"] == 2075 and T["4835_q2"] is True and 4000 - 3980 == 20 and 3005 < 3050, "4835")
C.ok(T["4836_q1"] == (1250, 2000, 950, 1050) and T["4836_q3"] == "C" and 1050 < 1200 < 1250, "4836")
C.ok(T["4837_q1"] == ("g", "kg") and T["4837_q2"] == "3 t", "4837")
C.ok(T["4838_q3"] == 250 and 500 + 200 + 100 == 800 and 1000 - 800 == 200, "4838")
C.ok(T["4839_q3"] == (1, 350) and 2000 - 650 - 350 == 1000, "4839")
C.ok(T["4840_q1"] == 3 and T["4840_q3"] == (2, 250) and 4 * 750 == 3000, "4840")
C.ok(T["4841_q2"] == 1008 and 1800 - 1008 == 792 and 2050 < 2500, "4841")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
