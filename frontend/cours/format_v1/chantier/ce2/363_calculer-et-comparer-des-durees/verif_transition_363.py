# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_363.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : durées recalculées en minutes ; aucune frise ajoutée à TRACKS.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig363", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)
for nom in ("cours_364.txt", "fiche_302.txt", "exercices.txt"):
    s = (ICI / nom).read_text(encoding="utf-8")
    C.ok(not any(chr(c) in s for c in range(1, 9)), nom + " : aucun caractère de contrôle")
C.ok(not any(n in FIG.TRACKS for n in FIG.NOUVELLES), "aucune frise ajoutée dans TRACKS")

C.ok(T["cours_tr_soixante"] == 240 and T["cours_tr_reculer"] == "14 h 00" and T["cours_tr_enchainer"] == (80, 1, 20), "cours")
C.ok(T["4878_q1"] == 135 == T["4878_q3"] and 95 - 60 == 35 and 3 * 60 + 10 == 190, "4878")
C.ok(T["4879_q1"] is True and T["4879_q2"] is True and (60 - 45) + 20 == 35, "4879")
C.ok(T["4880_q1"] == 40 and 40 + 5 == 45 and (60 - 35) + 15 == 40, "4880")
C.ok(T["4881_q1"] == 12 and T["4881_q3"] == 84 and (60 - 37) + 60 + 5 == 88, "4881")
C.ok(T["4882_q3"] == 975 == 16 * 60 + 15 and 20 * 60 + 50 + 85 == 22 * 60 + 15, "4882")
C.ok(T["4883_q3"] == 670 == 11 * 60 + 10 and 16 * 60 + 40 - 135 == 14 * 60 + 25, "4883")
C.ok(T["4884_q1"] == "8 h 48" and T["4884_q3"] == 132 and 13 * 60 + 45 + 50 + 75 == 15 * 60 + 50, "4884")
C.ok(T["4885_q1"] == 70 and T["4885_q3"] == "10 h 20" and 15 * 60 + 30 + 75 == 16 * 60 + 45, "4885")
C.ok(T["4886_q1"] == 10 and T["4886_q3"] == 20 and (11 * 60 + 5) - (10 * 60 + 55) == 10, "4886")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
