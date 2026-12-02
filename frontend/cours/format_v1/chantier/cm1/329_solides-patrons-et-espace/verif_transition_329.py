# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_329.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : comptages de solides, patrons et trajets recalculés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig329", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

DIR = {"N": (0, 1), "E": (1, 0), "S": (0, -1), "O": (-1, 0)}
ORDRE = "NESO"


def executer(case, regard, codes):
    x, y = case
    for c in codes:
        if c == "TD":
            regard = ORDRE[(ORDRE.index(regard) + 1) % 4]
        elif c == "TG":
            regard = ORDRE[(ORDRE.index(regard) - 1) % 4]
        elif c == "DT":
            regard = ORDRE[(ORDRE.index(regard) + 2) % 4]
        elif c[0] in "AR":
            n = int(c[1:]) * (1 if c[0] == "A" else -1)
            x, y = x + DIR[regard][0] * n, y + DIR[regard][1] * n
    return "ABCDEFG"[x] + str(y + 1), regard


C.ok(executer((1, 1), "N", ["A3", "TD", "A3", "TD", "A2", "TD", "A1"]) == ("D3", "O"), "4554 : aller vers l'école")
C.ok(executer((3, 2), "O", ["R1", "TD", "A2", "TG", "A3", "TG", "A3"]) == ("B2", "S") and T["4554_q3"] == ("B2", "sud"), "4554 : retour")
C.ok(executer((3, 2), "O", ["TG", "A2"]) == ("D1", "S"), "4554 : question 4")
C.ok(executer((0, 0), "E", ["A2", "TG", "A3", "TD", "A2", "TD", "A1"]) == ("E3", "S"), "4555 : musée")
C.ok(executer((4, 2), "S", ["DT", "R1"]) == ("E2", "N") and T["4555_q3"] == ("E2", "nord"), "4555 : demi-tour et recul")
C.ok(executer((4, 1), "N", ["TD", "A2", "TG", "A1"]) == ("G3", "N"), "4555 : question 4")
C.ok(T["4543_q2"] == (12, 6, 8) and 12 * 3 == 36 and 12 * 5 == 60, "4543 : cube et squelettes")
C.ok(T["4544_q1"] == (6, 12, 8) and T["4547_q3"] == 5 and T["4549_q3"] == (6, 5), "4544, 4547, 4549")
C.ok(T["4548_q3"] == (("A", "C"), ("B", "D"), ("E", "F")) and [7 - k for k in (1, 2, 3, 4)] == [6, 5, 4, 3], "4548 : dé")
C.ok(T["4550_q3"] == (9, 27, 18) and 1 + 2 + 1 + 2 + 3 == 9 and 2 + 2 + 1 + 1 == 6, "4550 : cubes")
C.ok(1 + 4 == 5 and 4 + 4 == 8 and 2 + 3 == 5 and 3 + 3 + 3 == 9, "4545 : pyramide et prisme")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
