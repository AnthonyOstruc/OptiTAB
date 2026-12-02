# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_333.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : chiffres, valeurs de rang et échanges recalculés depuis les nombres.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig333", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)


def val(k):
    return [int(d) * 10 ** (3 - j) for j, d in enumerate(str(k).zfill(4))]


def ecr(k):
    s = str(k)
    return s[:-3] + " " + s[-3:]


C.ok(T["cours_tr_tableau"] == (6248, val(6248)) and sum(val(6248)) == 6248, "cours : 6 248 décomposé")
C.ok(T["cours_tr_echange"] == 1000 and T["cours_tr_saut"] == [5700, 5800, 5900, 6000], "cours : échange et sauts de cent")
C.ok(T["4608_q2"] == (4205, True) and T["4608_q3"] == [ecr(4000), "200", "0", "5"] and 4000 + 200 + 5 == 4205, "4608")
C.ok(T["4609_q1"] == (1060, 7008, 9120) and T["4609_q3"] == (7080, 7008) and 7080 != 7008, "4609")
C.ok(T["4610_q1"] == (2480, 6003) and T["4610_q2"] == (6003, 6030), "4610")
C.ok(T["4611_q1"] == [ecr(5000), "700", "20", "6"] and T["4611_q3"] == 5826 and str(5826)[1] == "8", "4611")
C.ok(T["4612_q2"] == 8049 and T["4612_q3"] == 8409 and str(8409)[2] == "0", "4612")
C.ok(T["4613_q2"] == (4000, 4002), "4613 : 3 999 + 1")
C.ok(T["4614_q1"] == [ecr(1000), "200", "0", "8"] and sum(val(1208)) == 1208, "4614")
C.ok(T["4615_q3"] == (True, 2508) and sorted("2508") == sorted("0258"), "4615 : quatre cartes une fois")
C.ok(T["4616_q2"] == (val(6304)[1], val(6034)[2]) and T["4616_q3"] == 6340, "4616 : valeur du 3")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
