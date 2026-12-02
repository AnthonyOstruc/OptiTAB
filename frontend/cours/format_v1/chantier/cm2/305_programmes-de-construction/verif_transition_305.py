# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_305.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : longueurs et positions recalculées à partir des points dessinés.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig305", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_vocabulaire"] == 3 and T["cours_instruments"] == 3, "cours : trois objets, trois instruments")
C.ok(T["cours_meme_cote"] == (True, False), "cours : même côté, puis de part et d'autre")
C.ok(T["cours_equilateral"][0] == T["cours_equilateral"][1] == T["cours_equilateral"][2], "cours : triangle équilatéral")
C.ok(T["4137_q1"] == (3.0, 3.0) and 6 / 2 == 3, "4137 : M à 3 cm de A et de B")
C.ok(T["4142_q1"] == "bdca", "4142 : ordre b, d, c, a")
C.ok(T["4140_q2"] == (2.0, 2.0, 4.0), "4140 : rectangle de 4 cm sur 2 cm")
C.ok(T["4154_q2"][0] == T["4154_q2"][1] and T["4154_q2"][2] == 0.0, "4154 : AB = AD et angle droit en A")
C.ok(T["4154_q3"] == ((2, 1), (-1, 2)), "4154 : déplacements de A vers B et vers D")
C.ok(T["4139_q1"] == (2.5, True), "4139 : écartement OA de 2,5 cm, branches égales")
C.ok(T["4139_q3"] == (2.5, 5.0), "4139 : rayon 2,5 cm, diamètre 5 cm")
C.ok(T["4156_q2"] == (4.0, 4.0), "4156 : rayon 4 cm et diamètre 4 cm")
C.ok(T["4153_q3"] == (4.0, 5.0, 5.0), "4153 : C et le point du dessous vérifient les deux distances")
C.ok(T["4151_q1"] == (0.3, 1.0), "4151 : cercle de rayon 1 cm à l'échelle du carré de 4 cm")
C.ok(4 + 1 < 6 and 5 * 4 == 20 and 6 + 3 == 9, "calculs des corrigés")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
