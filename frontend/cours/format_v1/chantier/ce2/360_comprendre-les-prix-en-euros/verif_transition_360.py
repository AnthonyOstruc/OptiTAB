# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_360.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : montants recalculés indépendamment en centimes.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig360", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)
for nom in ("cours_361.txt", "fiche_299.txt", "exercices.txt"):
    s = (ICI / nom).read_text(encoding="utf-8")
    C.ok(not any(chr(c) in s for c in range(1, 9)), nom + " : aucun caractère de contrôle")


def prix(c):
    return f"{c // 100},{c % 100:02d} €"


C.ok(T["cours_tr_virgule"] == (prix(507), prix(570)) and T["cours_tr_centimes"] == 612 and T["cours_tr_composer"] == 265, "cours")
C.ok(T["4851_q1"] == prix(308) and T["4851_q3"] == (prix(380), prix(308)), "4851")
C.ok(T["4852_q1"] == 425 and T["4852_q2"] == 703 and 15 * 100 + 40 == 1540, "4852")
C.ok(T["4853_q1"] == prix(508) and 1000 + 200 + 50 + 10 == 1260 and prix(2005) == "20,05 €", "4853")
C.ok(T["4854_q1"] is True and T["4854_q2"] == 480 and 4 * 10 < 50 and 209 < 290, "4854")
C.ok(T["4855_q3"] == (20, 6) and 200 + 100 + 50 + 20 + 5 == 375 and 200 + 50 + 20 + 10 + 5 == 285, "4855")
C.ok(T["4856_q1"] == 35 and T["4856_q3"] == 500 and 500 - 340 == 160, "4856")
C.ok(T["4857_q1"] == 15 and T["4857_q3"] == (215, 1000) and 1000 - 630 == 370, "4857")
C.ok(T["4858_q3"] == ("A", "D") and sorted([809, 890, 850, 805]) == [805, 809, 850, 890] and 809 < 810 < 850, "4858")
C.ok(T["4859_q1"] == 906 and T["4859_q3"] == 54 and 580 - 508 == 72, "4859")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
