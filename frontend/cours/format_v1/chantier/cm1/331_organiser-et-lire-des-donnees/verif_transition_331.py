# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_331.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : effectifs, totaux, écarts et lectures recalculés depuis les données.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig331", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
S = FIG.SPECS
C = Controle(ICI)
C.structure(nb=10)

C.ok("tr_prets2" not in S, "SPECS non modifié par la transition")
C.ok(T["cours_tr_tableau"] == 8 and T["cours_tr_batons"] == (7, 3), "cours : comptage")
C.ok(T["cours_tr_totaux"] == (18, 17, 21, 14, 35, 35), "cours : totaux du tableau A-B")
C.ok(T["cours_tr_moitie"] == (20, 16) and 16 < 20 and T["cours_tr_placer"] == (3, 9), "cours : moitié et point placé")
C.ok(T["4573_enonce"] == (17, 8, 14, 12) and "otGreenDark" not in FIG.FIGURES["tr4573_enonce"], "4573 : énoncé sans réponse")
C.ok(T["4576_q1"] == sum(S["enquete"]["vals"]) == 10 and T["4576_q3"] == 6, "4576 : totaux")
C.ok(T["4573_q1"] == (14, 20) and T["4573_q2"] == (25, 26, 31, 20, 51, 51) and T["4573_q3"] == 11, "4573 : cases et totaux")
C.ok(T["4574_q1"] == (2, S["prets"]["vals"][1], S["prets"]["vals"][3]) and S["prets"]["step"] == 2, "4574 : lecture de mardi et jeudi")
C.ok(T["4572_q3"] == (sum(S["fruits"]["vals"]), 2 * max(S["fruits"]["vals"])) and 18 < 25, "4572 : moitié")
C.ok(T["4575_q3"] == 5 and 5 not in [int(c) for c in S["chiot"]["cats"]], "4575 : semaine 5 non mesurée")
C.ok(T["4579_q1"] == (10, S["tickets"]["vals"][1]), "4579 : barre fausse de mardi")
v = S["plante"]["vals"]
C.ok(T["4580_q2"] == [b - a for a, b in zip(v, v[1:])] and max(T["4580_q2"]) == 4, "4580 : écarts successifs")
a, b = FIG.DUAL["villes"]["a"], FIG.DUAL["villes"]["b"]
C.ok(T["4584_q1"] == (a[2], b[2], a[0], b[0]) and T["4584_q2"] == ((a[1], b[1]), (a[2], b[2]), (a[3], b[3])), "4584 : lectures des deux courbes")
C.ok(T["4583_q3"] == (sum(S["classes"]["vals"]), 0), "4583 : car de 60 places")
C.ok(T["4586_q3"] == divmod(sum(S["collecte"]["vals"]) - 7, 10) == (6, 3), "4586 : cartons")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
