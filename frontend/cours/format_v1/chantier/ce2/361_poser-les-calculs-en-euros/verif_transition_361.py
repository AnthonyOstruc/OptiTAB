# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_361.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : montants recalculés indépendamment en centimes.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig361", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)
for nom in ("cours_362.txt", "fiche_300.txt", "exercices.txt"):
    s = (ICI / nom).read_text(encoding="utf-8")
    C.ok(not any(chr(c) in s for c in range(1, 9)), nom + " : aucun caractère de contrôle")


def prix(c):
    return f"{c // 100},{c % 100:02d} €"


C.ok(T["cours_tr_ecrire"] == (prix(2500), prix(40)), "cours")
C.ok(T["4860_q3"] == 1986 and 1986 + 275 == 2261, "4860")
C.ok(T["4861_q1"] == prix(6800) and T["4861_q3"] == 11145 and 2560 + 900 == 3460, "4861")
C.ok(T["4862_q1"] == prix(68) and T["4862_q3"] == 853 and 370 + 45 == 415, "4862")
C.ok(T["4863_q1"] == (prix(14300), prix(54)) and T["4863_q3"] == 14721 and 2000 + 525 + 80 == 2605, "4863")
C.ok(T["4864_q3"] == 7456 and 7456 - 1530 == 5926 and 5000 - 2735 == 2265, "4864")
C.ok(T["4865_q1"] == (7300, 136) and T["4865_q3"] == 7436 and 3025 - 860 == 2165, "4865")
C.ok(T["4866_q3"] == 100 and 1875 + 985 == 2860 and 1265 + 755 == 2020, "4866")
C.ok(T["4867_q1"] == 1925 and T["4867_q3"] == 2000 and 835 + 590 == 1425 and 2000 - 1425 == 575, "4867")
C.ok(T["4868_q1"] == prix(68) and T["4868_q3"] == 4413 and 1240 + 7 == 1247, "4868")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
